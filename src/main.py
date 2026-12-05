#!/usr/bin/python3
# 	Send APRS position and telemetry from Raspberry Pi to APRS-IS.
# 	Copyright (C) 2026  HafiziRuslan
#
# 	This program is free software: you can redistribute it and/or modify
# 	it under the terms of the GNU General Public License as published by
# 	the Free Software Foundation, either version 3 of the License, or
# 	any later version.
#
# 	This program is distributed in the hope that it will be useful,
# 	but WITHOUT ANY WARRANTY; without even the implied warranty of
# 	MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# 	GNU General Public License for more details.
#
# 	You should have received a copy of the GNU General Public License
# 	along with this program. If not, see <https://www.gnu.org/licenses/>.
import asyncio
import contextlib
import datetime as dt
import json
import logging
import logging.handlers
import math
import multiprocessing
import os
import pickle
import platform
import random
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import tomllib
from collections import UserDict, deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import NamedTuple
from zoneinfo import ZoneInfo

import aiohttp
import aprslib
import aprslib.util
import dotenv
import psutil
from aprslib.exceptions import ConnectionError as APRSConnectionError
from aprslib.exceptions import ParseError as APRSParseError
from gpsdclient import GPSDClient
from itu_appendix42 import ItuAppendix42

import mic_e
import symbols


@dataclass
class Config:
	tmp_dir: str = '/var/tmp/RasPiAPRS'
	log_dir: str = '/var/log/RasPiAPRS'
	lib_dir: str = '/var/lib/RasPiAPRS'
	mmdvmhost_file: str = ''
	gps_file: str = f'{lib_dir}/gps.json'
	geoloc_cache_file: str = f'{lib_dir}/geoloc_cache.pkl'
	msg_tracking_file: str = f'{lib_dir}/msg_tracking.pkl'
	tg_loc_id_file: str = f'{tmp_dir}/tg_loc_id.tmp'
	status_file: str = f'{tmp_dir}/status.tmp'
	app_name: str = 'RasPiAPRS'
	project_url: str = 'https://git.new/RasPiAPRS'
	call: str = 'N0CALL'
	aprs_passcode: str | int = -1
	ssid: int = 0
	from_call: str = call
	to_call: str = 'APRASP'
	altitude: float = 0.0
	latitude: float = 0.0
	longitude: float = 0.0
	symbol: str = 'n'
	symbol_table: str = '/'
	symbol_overlay: str | None = None
	aprsis_server: str = 'svx-mys.ddnsfree.com,rotate.aprs2.net,rotate.aprs.net'
	aprsis_servers: list[str] = field(default_factory=lambda: ['svx-mys.ddnsfree.com', 'rotate.aprs2.net', 'rotate.aprs.net'])
	aprsis_port: int = 14580
	aprsis_filter: str | None = None
	phg_power: float | None = 0.1
	phg_height: float | None = 5
	phg_gain: float | None = 3
	phg_direction: float | None = 0
	mice_enabled: bool = False
	gpsd_enabled: bool = False
	gpsd_host: str | None = 'localhost'
	gpsd_port: int | None = 2947
	gpsd_sock: str | None = None
	smartbeaconing_enabled: bool = False
	smartbeaconing_fast_rate: int = 60
	smartbeaconing_fast_speed: int = 100
	smartbeaconing_min_turn_angle: int = 28
	smartbeaconing_min_turn_time: int = 5
	smartbeaconing_slow_rate: int = 600
	smartbeaconing_slow_speed: int = 10
	smartbeaconing_turn_slope: int = 255
	telegram_enabled: bool = False
	telegram_token: str | None = None
	telegram_cid: str | None = None
	telegram_tid: int | None = None
	telegram_loc_tid: int | None = None
	telegram_msg_tid: int | None = None
	whatsapp_enabled: bool = False
	whatsapp_number: str | None = None
	whatsapp_apikey: str | None = None
	signal_enabled: bool = False
	signal_number: str | None = None
	signal_apikey: str | None = None
	aprsphnet_enabled: bool = False
	aprsm7cov_enabled: bool = False
	aprssares_enabled: bool = False
	aprsmx_enabled: bool = False
	aprsthursdaycr_enabled: bool = False
	aprsthursday_enabled: bool = False
	aprsfridaykv50s_enabled: bool = False
	aprsaturday_enabled: bool = False
	aprshamfinity_enabled: bool = False
	aprspktnet_enabled: bool = False
	aprsmysunday_enabled: bool = False
	aprsmatutina_enabled: bool = False
	additional_sender: list[str] | None = None
	additional_sender_raw: str | None = None
	log_level_raw: int = 2
	log_max_size: float = 1.0
	log_max_count: int = 3
	_env_mtime: float = 0.0

	def __post_init__(self):
		self.app_name, self.project_url = self.get_app_metadata()
		self.reload()

	@staticmethod
	def get_app_metadata():
		repo_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
		git_sha = ''
		if shutil.which('git'):
			try:
				git_sha = subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD^'], cwd=repo_path).decode('ascii').strip()
			except Exception:
				pass
		meta = {'name': 'RasPiAPRS', 'version': '0.0', 'github': 'https://git.new/RasPiAPRS'}
		try:
			with open(os.path.join(repo_path, 'pyproject.toml'), 'rb') as f:
				data = tomllib.load(f).get('project', {})
				meta.update({k: data.get(k, meta[k]) for k in ['name', 'version']})
				meta['github'] = data.get('urls', {}).get('github', meta['github'])
		except Exception as e:
			logging.warning('Failed to load project metadata: %s', e)
		return f'{"/".join(filter(None, [meta["name"], meta["version"], git_sha]))}', meta['github']

	@staticmethod
	def _env_get_bool(key: str, default: str = 'False') -> bool:
		return os.getenv(key, default).lower() in ('true', '1', 't', 'y', 'yes')

	@staticmethod
	def _env_get_float(key: str, default: float) -> float:
		val = os.getenv(key)
		if val is None:
			return default
		try:
			return float(val)
		except (ValueError, TypeError):
			return default

	@staticmethod
	def _env_get_int(key: str, default: int, warning_msg: str | None = None) -> int:
		val = os.getenv(key)
		if val is None:
			return default
		try:
			return int(val)
		except (ValueError, TypeError):
			if warning_msg:
				logging.warning('%s, using %d', warning_msg, default)
			return default

	@staticmethod
	def _env_get_int_or_none(key: str) -> int | None:
		val = os.getenv(key)
		if val is None:
			return None
		try:
			return int(val)
		except (ValueError, TypeError):
			return None

	@staticmethod
	@contextlib.contextmanager
	def _atomic_write(file_path: str):
		"""Context manager for atomic file writing, preserving permissions and ownership."""
		abs_path = os.path.abspath(file_path)
		fd, temp_path = tempfile.mkstemp(dir=os.path.dirname(abs_path), text=True)
		try:
			with os.fdopen(fd, 'w') as f_tmp:
				yield f_tmp
			if os.path.exists(file_path):
				shutil.copymode(file_path, temp_path)
				if hasattr(os, 'geteuid') and os.geteuid() == 0:
					st = os.stat(file_path)
					shutil.chown(temp_path, user=st.st_uid, group=st.st_gid)
			os.replace(temp_path, file_path)
		except Exception:
			if os.path.exists(temp_path):
				os.remove(temp_path)
			raise

	def reload(self):
		"""Reload configuration from environment variables."""
		env_file = '.env'
		try:
			current_mtime = os.path.getmtime(env_file)
		except OSError:
			current_mtime = 0.0
		if self._env_mtime != 0.0 and current_mtime <= self._env_mtime and self.mmdvmhost_file:
			return
		self._env_mtime = current_mtime
		dotenv.load_dotenv(env_file, override=True)
		self.log_level_raw = self._env_get_int('LOG_LEVEL', 2)
		self.log_max_size = self._env_get_float('LOG_MAX_SIZE', 1.0)
		self.log_max_count = self._env_get_int('LOG_MAX_COUNT', 3)
		self.call = os.getenv('APRS_CALL', 'N0CALL')
		self.ssid = os.getenv('APRS_SSID', '0')
		self.symbol_table = os.getenv('APRS_SYMBOL_TABLE', '/')
		self.symbol = os.getenv('APRS_SYMBOL', 'n')
		self.latitude = self._env_get_float('APRS_LATITUDE', 0.0)
		self.longitude = self._env_get_float('APRS_LONGITUDE', 0.0)
		self.altitude = self._env_get_float('APRS_ALTITUDE', 0.0)
		mmdvm_file_from_env = os.getenv('MMDVMHOST_FILE')
		if mmdvm_file_from_env:
			self.mmdvmhost_file = mmdvm_file_from_env
		else:
			self.mmdvmhost_file = ''
			for proc in psutil.process_iter(['name', 'cmdline']):
				if proc.info['name'] == 'MMDVMHost' and proc.info['cmdline']:
					for arg in proc.info['cmdline']:
						if ('MMDVM.ini' in arg or 'mmdvmhost' in arg) and os.path.isfile(arg) and os.access(arg, os.R_OK):
							self.mmdvmhost_file = arg
							logging.info('Found MMDVMHost configuration from active process: %s', self.mmdvmhost_file)
							break
					if self.mmdvmhost_file:
						break
			if not self.mmdvmhost_file:
				for p in ['/etc/mmdvmhost', '/etc/MMDVM.ini', '/opt/MMDVMHost/MMDVM.ini', '/opt/MMDVM_Bridge/MMDVM_Bridge.ini']:
					if os.path.isfile(p) and os.access(p, os.R_OK):
						self.mmdvmhost_file = p
						break
		self.phg_power = self._env_get_float('PHG_POWER', 0.1)
		self.phg_height = self._env_get_float('PHG_HEIGHT', 5.0)
		self.phg_gain = self._env_get_float('PHG_GAIN', 3)
		self.phg_direction = self._env_get_float('PHG_DIRECTION', 0)
		self.mice_enabled = self._env_get_bool('MIC-E_ENABLE')
		aprsis_servers_raw = os.getenv('APRSIS_SERVER', 'rotate.aprs2.net,rotate.aprs.net')
		self.aprsis_servers = [s.strip() for s in aprsis_servers_raw.split(',') if s.strip()]
		if not self.aprsis_servers:
			self.aprsis_servers = ['rotate.aprs2.net', 'rotate.aprs.net']
		self.aprsis_port = self._env_get_int('APRSIS_PORT', 14580, 'APRSIS Port value error')
		self.aprsis_filter = os.getenv('APRSIS_FILTER')
		self.aprs_passcode = os.getenv('APRS_PASSCODE')
		self.gpsd_enabled = self._env_get_bool('GPSD_ENABLE')
		if self.gpsd_enabled:
			self.gpsd_host = os.getenv('GPSD_HOST')
			self.gpsd_port = self._env_get_int_or_none('GPSD_PORT')
			self.gpsd_sock = os.getenv('GPSD_SOCK')
			if not self.gpsd_sock and not (self.gpsd_host and self.gpsd_port):
				self.gpsd_host = 'localhost'
				self.gpsd_port = 2947
		self.smartbeaconing_enabled = self._env_get_bool('SMARTBEACONING_ENABLE')
		if self.smartbeaconing_enabled:
			self.smartbeaconing_fast_speed = self._env_get_int('SMARTBEACONING_FASTSPEED', 100)
			self.smartbeaconing_slow_speed = self._env_get_int('SMARTBEACONING_SLOWSPEED', 10)
			self.smartbeaconing_fast_rate = self._env_get_int('SMARTBEACONING_FASTRATE', 60)
			self.smartbeaconing_slow_rate = self._env_get_int('SMARTBEACONING_SLOWRATE', 600)
			self.smartbeaconing_min_turn_angle = self._env_get_int('SMARTBEACONING_MINTURNANGLE', 28)
			self.smartbeaconing_turn_slope = self._env_get_int('SMARTBEACONING_TURNSLOPE', 255)
			self.smartbeaconing_min_turn_time = self._env_get_int('SMARTBEACONING_MINTURNTIME', 5)
		self.telegram_enabled = self._env_get_bool('TELEGRAM_ENABLE')
		if self.telegram_enabled:
			self.telegram_token = os.getenv('TELEGRAM_TOKEN')
			self.telegram_cid = os.getenv('TELEGRAM_CHAT_ID')
			self.telegram_tid = self._env_get_int_or_none('TELEGRAM_TOPIC_ID')
			self.telegram_msg_tid = self._env_get_int_or_none('TELEGRAM_MSG_TOPIC_ID')
			self.telegram_loc_tid = self._env_get_int_or_none('TELEGRAM_LOC_TOPIC_ID')
		self.whatsapp_enabled = self._env_get_bool('WHATSAPP_ENABLE')
		if self.whatsapp_enabled:
			self.whatsapp_number = os.getenv('WHATSAPP_NUMBER')
			self.whatsapp_apikey = os.getenv('WHATSAPP_API_KEY')
		self.signal_enabled = self._env_get_bool('SIGNAL_ENABLE')
		if self.signal_enabled:
			self.signal_number = os.getenv('SIGNAL_NUMBER')
			self.signal_apikey = os.getenv('SIGNAL_API_KEY')
		self.aprsphnet_enabled = self._env_get_bool('APRSPHNET_ENABLE')
		self.aprsm7cov_enabled = self._env_get_bool('APRSM7COV_ENABLE')
		self.aprssares_enabled = self._env_get_bool('APRSSARES_ENABLE')
		self.aprsmx_enabled = self._env_get_bool('APRSMX_ENABLE')
		self.aprsthursdaycr_enabled = self._env_get_bool('APRSTHURSDAYCR_ENABLE')
		self.aprsthursday_enabled = self._env_get_bool('APRSTHURSDAY_ENABLE')
		self.aprsfridaykv50s_enabled = self._env_get_bool('APRSFRIDAYKV50S_ENABLE')
		self.aprsaturday_enabled = self._env_get_bool('APRSATURDAY_ENABLE')
		self.aprshamfinity_enabled = self._env_get_bool('APRSHAMFINITY_ENABLE')
		self.aprspktnet_enabled = self._env_get_bool('APRSPKTNET_ENABLE')
		self.aprsmysunday_enabled = self._env_get_bool('APRSMYSUNDAY_ENABLE')
		self.aprsmatutina_enabled = self._env_get_bool('APRSMATUTINA_ENABLE')
		self.additional_sender_raw = os.getenv('ADDITIONAL_SENDER')
		self.validate()

	def validate(self):
		"""Validate and normalize configuration values."""
		ssid_raw = self.ssid
		try:
			if isinstance(ssid_raw, str) and ssid_raw.isalpha() and len(ssid_raw) == 1:
				ssid_upper = ssid_raw.upper()
				if 'A' <= ssid_upper <= 'Z':
					self.ssid = ssid_upper
				else:
					logging.warning("Invalid SSID '%s' provided. SSID must be a single letter from A-Z or a number 0-15.", ssid_raw)
			else:
				self.ssid = int(ssid_raw)
				if not (0 <= self.ssid <= 15):
					logging.warning("Invalid SSID '%s' provided. SSID must be a number between 0 and 15.", ssid_raw)
		except ValueError:
			logging.warning("Invalid SSID '%s' provided. SSID must be a number or a single letter.", ssid_raw)
		except Exception as e:
			logging.warning("Error processing SSID '%s': %s", ssid_raw, e)
		self.from_call = self.call if self.ssid == 0 else f'{self.call}-{self.ssid}'
		if self.symbol_table not in ['/', '\\']:
			self.symbol_overlay = self.symbol_table
		else:
			self.symbol_overlay = None
		if not self.aprs_passcode:
			logging.warning('No passcode provided. Generating one.')
			self.aprs_passcode = aprslib.passcode(self.call)
		self.additional_sender = None
		events_active = any(
			[
				self.aprsphnet_enabled,
				self.aprsm7cov_enabled,
				self.aprssares_enabled,
				self.aprsmx_enabled,
				self.aprsthursdaycr_enabled,
				self.aprsthursday_enabled,
				self.aprsfridaykv50s_enabled,
				self.aprsaturday_enabled,
				self.aprshamfinity_enabled,
				self.aprspktnet_enabled,
				self.aprsmysunday_enabled,
				self.aprsmatutina_enabled,
			]
		)
		if events_active and self.additional_sender_raw:
			ituappendix42 = ItuAppendix42()
			valid_senders = []
			raw_senders = self.additional_sender_raw.split(',')
			needs_cleanup = False
			blocked_senders = {
				'N0SIGN',
				'1234567',
				'206',
				'SHERIFF',
				'CALLSIGN',
				'SCIROCCO',
				'SCIROCCM',
				'TEST',
				'LINK',
				'PISTAR',
				'G1NGER',
				'EMCOMM',
				'ST0NY',
			}
			for sender in raw_senders:
				sender = sender.strip().upper()
				if not sender or sender in blocked_senders:
					if sender in blocked_senders:
						needs_cleanup = True
					continue
				base, ssid_str = sender.rsplit('-', 1) if '-' in sender else (sender, None)
				is_valid = False
				if ituappendix42.fullmatch(base) and (ssid_str is None or (ssid_str.isdigit() and 0 <= int(ssid_str) <= 15)):
					is_valid = True
				if is_valid:
					valid_senders.append(sender)
				else:
					logging.warning('Invalid ITU callsign format: %s. Removing from configuration.', sender)
					needs_cleanup = True
			if valid_senders:
				self.additional_sender = valid_senders
			if needs_cleanup:
				self._cleanup_env_senders(valid_senders)
		all_callsigns_for_group_filter = []
		if self.from_call:
			all_callsigns_for_group_filter.append(f'{self.call}*')
		if self.additional_sender:
			all_callsigns_for_group_filter.extend([f'{s}*' for s in self.additional_sender])
		filter_parts = []
		if self.aprsis_filter and self.aprsis_filter.strip():
			for part in self.aprsis_filter.strip().split():
				stripped_part = part.strip()
				if stripped_part and stripped_part not in filter_parts:
					filter_parts.append(stripped_part)
		if all_callsigns_for_group_filter:
			unique_group_calls = list(set(all_callsigns_for_group_filter))
			group_filter_string = 'g/' + '/'.join(unique_group_calls)
			if group_filter_string not in filter_parts:
				filter_parts.append(group_filter_string)
		if f'u/{self.to_call}/APP642' not in filter_parts:
			filter_parts.append(f'u/{self.to_call}/APP642')
		if filter_parts:
			self.aprsis_filter = ' '.join(filter_parts)
		else:
			self.aprsis_filter = None
		logging.debug('Final constructed APRS-IS filter: %s', self.aprsis_filter)

	def _cleanup_env_senders(self, valid_senders: list[str]):
		"""Update .env file to remove invalid senders."""
		env_path = '.env'
		if not os.path.exists(env_path):
			return
		try:
			with open(env_path, 'r') as f:
				lines = f.readlines()
			new_lines = []
			for line in lines:
				if line.strip().startswith('ADDITIONAL_SENDER='):
					comment = ''
					if '#' in line:
						comment = ' ' + line[line.find('#') :].strip()
					new_lines.append(f'ADDITIONAL_SENDER={",".join(valid_senders)}{comment}\n')
				else:
					new_lines.append(line)
			try:
				with self._atomic_write(env_path) as f_tmp:
					f_tmp.writelines(new_lines)
			except (PermissionError, OSError):
				content = ''.join(new_lines)
				subprocess.run(['sudo', 'tee', env_path], input=content, text=True, capture_output=True, check=True)
			logging.info('Cleaned up invalid senders in %s', env_path)
		except Exception as e:
			logging.error('Failed to cleanup .env file: %s', e)


def configure_logging(cfg: Config):
	"""Sets up logging."""
	log_dir = cfg.log_dir
	if not os.path.exists(log_dir) or not os.access(log_dir, os.W_OK):
		log_dir = 'logs'
	os.makedirs(log_dir, exist_ok=True)
	logger = logging.getLogger()
	for handler in logger.handlers[:]:
		logger.removeHandler(handler)
	log_level_map = {
		0: 100,  # OFF
		1: logging.DEBUG,
		2: logging.INFO,
		3: logging.WARNING,
		4: logging.ERROR,
		5: logging.CRITICAL,
	}
	log_level = log_level_map.get(cfg.log_level_raw)
	logger.setLevel(log_level)
	for name in ['aiohttp', 'aprslib', 'asyncio', 'geopy', 'gpsdclient', 'hpack', 'httpx', 'telegram', 'urllib3']:
		logging.getLogger(name).setLevel(max(log_level, logging.WARNING))

	class ISO8601Formatter(logging.Formatter):
		def formatTime(self, record, datefmt=None):
			return dt.datetime.fromtimestamp(record.created, dt.UTC).astimezone().isoformat(timespec='milliseconds')

	class LevelFilter(logging.Filter):
		def __init__(self, level):
			self.level = level

		def filter(self, record):
			return record.levelno == self.level

	class DuplicateFilter(logging.Filter):
		"""Filter that prevents logging the same message within a window."""

		def __init__(self, maxlen=100):
			super().__init__()
			self.seen = deque(maxlen=maxlen)

		def filter(self, record):
			msg = record.getMessage()
			if msg in self.seen:
				return False
			self.seen.append(msg)
			return True

	formatter = ISO8601Formatter('%(asctime)s | %(levelname)-8s | %(threadName)-12s | %(name)s.%(funcName)s:%(lineno)d | %(message)s')
	traffic_formatter = ISO8601Formatter('%(asctime)s | %(message)s')
	console = logging.StreamHandler()
	console.setLevel(logging.WARNING)
	console.setFormatter(formatter)
	logger.addHandler(console)

	class NumberedRotatingFileHandler(logging.handlers.RotatingFileHandler):
		"""RotatingFileHandler with backup number before the extension."""

		def doRollover(self):
			"""Do a rollover, with numbering before the extension."""
			if self.stream:
				self.stream.close()
				self.stream = None
			if self.backupCount > 0:
				name, ext = os.path.splitext(self.baseFilename)
				for i in range(self.backupCount - 1, 0, -1):
					sfn, dfn = f'{name}{i}{ext}', f'{name}{i + 1}{ext}'
					if os.path.exists(sfn):
						if os.path.exists(dfn):
							os.remove(dfn)
						os.rename(sfn, dfn)
				dfn = f'{name}1{ext}'
				if os.path.exists(dfn):
					os.remove(dfn)
				self.rotate(self.baseFilename, dfn)
			if not self.delay:
				self.stream = self._open()

	log_files = {
		logging.DEBUG: 'debug.log',
		logging.INFO: 'info.log',
		logging.WARNING: 'warning.log',
		logging.ERROR: 'error.log',
		logging.CRITICAL: 'critical.log',
	}
	max_size = cfg.log_max_size * 1024 * 1024
	max_count = cfg.log_max_count

	def add_file_handler(target, fname, lvl, fmt, flt=None):
		try:
			path = os.path.join(log_dir, fname)
			h = NumberedRotatingFileHandler(path, maxBytes=max_size, backupCount=max_count)
			h.setLevel(lvl)
			h.setFormatter(fmt)
			if flt:
				h.addFilter(flt)
			target.addHandler(h)
		except (OSError, PermissionError) as e:
			logging.error('Failed to create %s: %s', fname, e)

	for lvl, fname in log_files.items():
		if lvl >= log_level:
			add_file_handler(logger, fname, lvl, formatter, LevelFilter(lvl))

	traffic_logger = logging.getLogger('aprs.traffic')
	traffic_logger.propagate = False
	traffic_logger.setLevel(logging.DEBUG)
	add_file_handler(traffic_logger, 'aprs_traffic.log', logging.DEBUG, traffic_formatter, DuplicateFilter())


class PersistentCounter:
	"""Base class for persistent counters that read/write a value from/to a file."""

	def __init__(self, path, modulo):
		self.file_path = path
		self.modulo = modulo
		self._count = 0
		self._load()

	def _load(self):
		"""Load the counter value from the file."""
		try:
			with open(self.file_path) as fds:
				self._count = int(fds.readline())
			if self._count >= self.modulo:
				self._count = 0
		except (OSError, ValueError):
			self._count = 0

	def _save(self):
		"""Save the counter value to the file."""
		try:
			with open(self.file_path, 'w') as fds:
				fds.write(f'{self._count:d}')
		except OSError:
			pass

	def __iter__(self):
		return self

	def __next__(self):
		self._count = (1 + self._count) % self.modulo
		if self._count == 0:
			self._count = 1
		self._save()
		return self._count


class PersistentDict(UserDict):
	"""A dictionary that is persisted to a JSON or pickle file."""

	def __init__(self, path):
		self.file_path = path
		self._is_pickle = self.file_path.endswith('.pkl')
		super().__init__(self._load())

	def _load(self):
		"""Load the dictionary data from the file."""
		if not os.path.exists(self.file_path):
			return {}
		if self._is_pickle:
			try:
				with open(self.file_path, 'rb') as f:
					data = pickle.load(f)
			except (OSError, ValueError, pickle.UnpicklingError) as e:
				logging.warning('Failed to load persistent dict from %s: %s', self.file_path, e)
				return {}
		else:
			try:
				with open(self.file_path, 'r') as f:
					data = json.load(f)
			except (OSError, ValueError, json.JSONDecodeError) as e:
				logging.warning('Failed to load persistent dict from %s: %s', self.file_path, e)
				return {}
		if isinstance(data, dict):
			return data
		logging.warning('Data in %s is not a dictionary, ignoring.', self.file_path)
		return {}

	def _save(self):
		"""Save the dictionary data to the file."""
		if self._is_pickle:
			try:
				with open(self.file_path, 'wb') as f:
					pickle.dump(self.data, f)
			except OSError as e:
				logging.error('Failed to save persistent dict to %s: %s', self.file_path, e)
		else:
			try:
				with open(self.file_path, 'w') as f:
					json.dump(self.data, f)
			except OSError as e:
				logging.error('Failed to save persistent dict to %s: %s', self.file_path, e)

	def reload(self):
		"""Reload data from disk."""
		self.data = self._load()

	def flush(self):
		"""Force save to disk."""
		self._save()


class CaseInsensitiveDict(dict):
	"""Class to preserve the original case of keys while maintaining case-insensitivity and remove spaces."""

	def __init__(self, *args, **kwargs):
		self._store = {}
		super().__init__(*args, **kwargs)
		self.update(*args, **kwargs)

	def __setitem__(self, key, value):
		lower_key = key.lower().replace(' ', '')
		self._store[lower_key] = key
		super().__setitem__(lower_key, value)

	def __getitem__(self, key):
		return super().__getitem__(key.lower().replace(' ', ''))

	def __delitem__(self, key):
		lower_key = key.lower().replace(' ', '')
		del self._store[lower_key]
		super().__delitem__(lower_key)

	def items(self):
		return [(self._store[key], value) for key, value in super().items()]


class Sequence(PersistentCounter):
	"""Class to manage APRS sequence."""

	def __init__(self, lib_dir, name='sequence', modulo=100):
		super().__init__(f'{lib_dir}/{name}.seq', modulo)


class Timer(PersistentCounter):
	"""Class to manage persistent timer."""

	def __init__(self, tmp_dir, name='timer', modulo=86400):
		super().__init__(f'{tmp_dir}/{name}.tmr', modulo)


class APRSConverter:
	"""Utility class for APRS data conversions."""

	@staticmethod
	def lat_to_aprs(lat):
		"""Format latitude for APRS."""
		return aprslib.util.latitude_to_ddm(lat)

	@staticmethod
	def lon_to_aprs(lon):
		"""Format longitude for APRS."""
		return aprslib.util.longitude_to_ddm(lon)

	@staticmethod
	def alt_to_aprs(alt):
		"""Format altitude for APRS."""
		return aprslib.util.comment_altitude(alt)

	@staticmethod
	def cse_to_aprs(cse):
		"""Format course for APRS."""
		cse = cse % 360 if cse else 0
		cse = max(0, cse)
		cse = min(359, cse)
		return f'{cse:03.0f}'

	@staticmethod
	def _format_speed(val):
		"""Format speed for APRS with clamping."""
		val = max(0, min(999, val))
		return f'{val:03.0f}'

	@classmethod
	def spd_to_kmh(cls, spd):
		"""Format speed for APRS (mps to kmh)."""
		val = spd * 3.6 if spd else 0
		return cls._format_speed(val)

	@classmethod
	def spd_to_knot(cls, spd):
		"""Format speed for APRS (mps to knots)."""
		val = spd / 0.51444 if spd else 0
		return cls._format_speed(val)

	@staticmethod
	def latlon_to_grid(lat, lon, precision=6):
		"""Convert position to grid square."""
		lon += 180
		lat += 90
		field_lon = int(lon // 20)
		field_lat = int(lat // 10)
		grid = chr(field_lon + ord('A')) + chr(field_lat + ord('A'))
		if precision >= 4:
			square_lon = int((lon % 20) // 2)
			square_lat = int((lat % 10) // 1)
			grid += str(square_lon) + str(square_lat)
		if precision >= 6:
			subsq_lon = int(((lon % 2) / 2) * 24)
			subsq_lat = int(((lat % 1) / 1) * 24)
			grid += chr(subsq_lon + ord('a')) + chr(subsq_lat + ord('a'))
		return grid


class GPSFix(NamedTuple):
	"""Named structure for GPS position data."""

	timestamp: dt.datetime
	lat: float
	lon: float
	alt: float
	spd: float
	cse: float


class SATFix(NamedTuple):
	"""Named structure for GPS position data."""

	timestamp: dt.datetime
	uSat: float
	nSat: float


class GPSHandler:
	"""Class to handle GPS data retrieval and management."""

	def __init__(self, cfg):
		self.cfg = cfg
		self.healthy = True
		self.unhealthy_warning_sent = False
		fallback_lat, fallback_lon, fallback_alt = self._get_fallback_location()
		self._current_pos = GPSFix(dt.datetime.now(dt.UTC), fallback_lat, fallback_lon, fallback_alt, 0.0, 0.0)
		self._current_sat = SATFix(dt.datetime.now(dt.UTC), 0, 0)
		self.last_valid_pos = None

	def _parse_gps_time(self, raw_time):
		"""Parse ISO8601 time string from GPSD to datetime object."""
		if isinstance(raw_time, str):
			try:
				return dt.datetime.fromisoformat(raw_time)
			except ValueError:
				pass
		return dt.datetime.now(dt.UTC)

	def _fetch_from_gpsd(self, filter_class):
		"""Worker function to fetch data from GPSD synchronously."""
		host = self.cfg.gpsd_host or 'localhost'
		port = self.cfg.gpsd_port or 2947
		sock_path = self.cfg.gpsd_sock
		client = None
		sock = None
		try:
			if sock_path:
				import socket

				sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
				sock.settimeout(10)
				sock.connect(sock_path)
				sock.sendall(b'?WATCH={"enable":true,"json":true}\n')
				sock.sendall(b'?POLL;\n')
				lines = sock.makefile('r', encoding='utf-8')
			else:
				client = GPSDClient(host=host, port=port, timeout=10)
				lines = client.gpsd_lines()
			for i, line in enumerate(lines):
				if not sock_path and i == 1 and hasattr(client, 'sock') and client.sock:
					client.sock.sendall(b'?POLL;\n')
				answ = line.strip()
				if not answ or answ.startswith('{"class":"VERSION"'):
					if filter_class == 'VERSION' and answ.startswith('{"class":"VERSION"'):
						return json.loads(answ)
					continue
				result = json.loads(answ)
				res_class = result.get('class')
				if res_class == filter_class:
					if filter_class == 'TPV' and result.get('mode', 0) > 1:
						return result
					if filter_class == 'SKY' and result.get('satellites'):
						return result
					if filter_class not in ('TPV', 'SKY'):
						return result
				elif res_class == 'POLL' and filter_class in ('TPV', 'SKY'):
					if filter_class == 'TPV' and 'tpv' in result:
						for tpv in reversed(result['tpv']):
							if tpv.get('mode', 0) > 1:
								return tpv
					if filter_class == 'SKY' and 'sky' in result:
						for sky in reversed(result['sky']):
							if sky.get('satellites'):
								return sky
			return None
		finally:
			if sock:
				sock.close()
			if client:
				client.close()

	async def _retrieve_data(self, filter_class, log_name):
		"""Retrieve data from GPSD via executor to prevent blocking."""
		if not self.cfg.gpsd_enabled:
			return None
		loop = asyncio.get_running_loop()
		max_retries = 3
		retry_delay = 1
		for attempt in range(max_retries):
			try:
				result = await loop.run_in_executor(None, self._fetch_from_gpsd, filter_class)
				if result:
					if not self.healthy:
						logging.info('GPSD (%s) connection restored.', log_name)
					self.healthy = True
					self.unhealthy_warning_sent = False
					return result
				logging.debug('GPS %s data currently unavailable (attempt %d/%d).', log_name, attempt + 1, max_retries)
				break
			except (ConnectionError, OSError, TimeoutError) as e:
				if self.healthy or not self.unhealthy_warning_sent:
					logging.error('GPSD (%s) connection error (attempt %d/%d): %s', log_name, attempt + 1, max_retries, e)
					self.unhealthy_warning_sent = True
				self.healthy = False
				if attempt < max_retries - 1:
					await asyncio.sleep(retry_delay)
					retry_delay = min(retry_delay * 2, 10)
					continue
				else:
					logging.error('GPSD (%s) all retry attempts failed.', log_name)
			except Exception as e:
				logging.error('GPSD (%s) unexpected error: %s', log_name, e, exc_info=True)
				self.healthy = False
				self.unhealthy_warning_sent = True
				break
		return None

	async def run_polling(self):
		"""Continuously poll GPSD for data in the background."""
		if not self.cfg.gpsd_enabled:
			return
		while True:
			if not self.healthy:
				await asyncio.sleep(15)
				continue
			pos_res = await self._retrieve_data('TPV', 'position')
			if pos_res:
				self._current_pos = GPSFix(
					timestamp=self._parse_gps_time(pos_res.get('time')),
					lat=pos_res.get('lat', 0.0),
					lon=pos_res.get('lon', 0.0),
					alt=pos_res.get('alt', 0.0),
					spd=pos_res.get('speed', 0.0),
					cse=pos_res.get('magtrack', 0.0) or pos_res.get('track', 0.0),
				)
				self.last_valid_pos = self._current_pos
				self._save_cache(self._current_pos.lat, self._current_pos.lon, self._current_pos.alt)
				logging.debug(
					'GPSD pos data: [time: %s, lat: %f, lon: %f, alt: %0.1f, spd: %0.0f, cse: %0.0f]',
					self._current_pos.timestamp.astimezone().isoformat(timespec='seconds'),
					self._current_pos.lat,
					self._current_pos.lon,
					self._current_pos.alt,
					self._current_pos.spd,
					self._current_pos.cse,
				)
			sat_res = await self._retrieve_data('SKY', 'satellite')
			if sat_res:
				satellites = sat_res.get('satellites', [])
				uSat = sum(1 for s in satellites if s.get('used'))
				nSat = len(satellites)
				self._current_sat = SATFix(timestamp=self._parse_gps_time(sat_res.get('time')), uSat=uSat, nSat=nSat)
				logging.debug(
					'GPSD sat data: [time: %s, uSat: %d, nSat: %d]',
					self._current_sat.timestamp.astimezone().isoformat(timespec='seconds'),
					self._current_sat.uSat,
					self._current_sat.nSat,
				)
			await asyncio.sleep(1)

	def _get_fallback_location(self):
		"""Retrieve location from cache or config (Static I/O)."""
		try:
			gps_cache = PersistentDict(self.cfg.gps_file)
			lat = float(gps_cache.get('lat', self.cfg.latitude))
			lon = float(gps_cache.get('lon', self.cfg.longitude))
			alt = float(gps_cache.get('alt', self.cfg.altitude))
			return lat, lon, alt
		except (ValueError, TypeError):
			return self.cfg.latitude, self.cfg.longitude, self.cfg.altitude

	def _save_cache(self, lat, lon, alt):
		"""Save GPS location to cache file."""
		try:
			cache = PersistentDict(self.cfg.gps_file)
			cache.update({'lat': lat, 'lon': lon, 'alt': alt})
			cache.flush()
		except Exception as e:
			logging.debug('Failed to save GPS cache: %s', e)

	async def get_loc_and_sat(self, gps_data=None):
		"""Returns current data immediately from memory."""
		if gps_data:
			pos, sat = gps_data
		else:
			now = dt.datetime.now(dt.UTC)
			if not self.healthy or (now - max(self._current_pos.timestamp, self._current_sat.timestamp)).total_seconds() > 600:
				lat, lon, alt = self._get_fallback_location()
				self._current_pos = GPSFix(now, lat, lon, alt, 0.0, 0.0)
				self._current_sat = SATFix(now, 0, 0)
			pos, sat = self._current_pos, self._current_sat
		dist = self.calculate_distance(pos.lat, pos.lon, self.cfg.latitude, self.cfg.longitude)
		if dist <= 30:
			pos = pos._replace(lat=self.cfg.latitude, lon=self.cfg.longitude, alt=self.cfg.altitude)
		return pos, sat

	async def run_health_check(self):
		"""Periodically check the health of the GPSD service."""
		if not self.cfg.gpsd_enabled:
			self.healthy = False
			return
		loop = asyncio.get_running_loop()
		check_interval = 30
		while True:
			start_time = time.monotonic()
			try:
				result = await loop.run_in_executor(None, self._fetch_from_gpsd, 'VERSION')
				if result:
					if not self.healthy:
						logging.info('GPSD connection restored.')
						self.unhealthy_warning_sent = False
					self.healthy = True
				else:
					raise ConnectionError('Empty response from GPSD')
			except (ConnectionError, OSError, TimeoutError, Exception) as e:
				if self.healthy:
					logging.warning('GPSD connection lost or failed: %s', e)
				self.healthy = False
			elapsed = time.monotonic() - start_time
			await asyncio.sleep(max(0, check_interval - elapsed))

	@staticmethod
	async def get_coordinates():
		"""Get approximate latitude and longitude using IP address lookup."""
		url = 'http://ip-api.com/json/'
		try:
			async with aiohttp.ClientSession() as session, session.get(url) as response:
				data = await response.json()
		except Exception as err:
			logging.error('Failed to fetch coordinates from %s: %s', url, err)
			return 0, 0
		else:
			try:
				logging.debug('IP-Position: %f, %f', data['lat'], data['lon'])
				return data['lat'], data['lon']
			except (KeyError, TypeError) as err:
				logging.error('Unexpected response format: %s', err)
				return 0, 0

	@staticmethod
	def calculate_distance(lat1, lon1, lat2, lon2):
		"""Calculate distance between two coordinates in meters using Haversine formula."""
		R = 6371000
		phi1 = math.radians(lat1)
		phi2 = math.radians(lat2)
		delta_lat_rad = math.radians(lon2 - lon1)
		delta_lon_rad = math.radians(lon2 - lon1)
		a = math.sin(delta_lat_rad / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lon_rad / 2) ** 2
		a = max(0.0, min(1.0, a))
		c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
		return R * c


class Geolocation:
	"""Class to handle reverse geocoding logic."""

	def __init__(self, app_name, project_url, cache_file):
		self._app_name = app_name
		self._project_url = project_url
		self._cache = PersistentDict(cache_file)
		self._geolocator = None

	def get_address(self, lat, lon):
		"""Get address from coordinates, using a local cache."""
		from geopy.geocoders import Nominatim

		coord_key = f'{lat:.4f},{lon:.4f}'
		if coord_key in self._cache:
			return self._cache[coord_key]
		if self._geolocator is None:
			self._geolocator = Nominatim(user_agent=f'{self._app_name} (+{self._project_url})', timeout=10)
		try:
			location = self._geolocator.reverse((lat, lon), exactly_one=True, namedetails=True, addressdetails=True)
			if location:
				address = location.raw['address']
				self._cache[coord_key] = address
				self._cache.flush()
				logging.debug('Address cached for requested coordinates: %s', coord_key)
				return address
			logging.warning('No address found for provided coordinates: %s', coord_key)
			return None
		except Exception as e:
			logging.error('Error getting address: %s', e)
			return None

	@staticmethod
	def format_address(address, include_flag=False):
		"""Format address dictionary into a string."""
		if not address:
			return ''
		area = address.get('suburb') or address.get('town') or address.get('city') or address.get('district') or ''
		cc_str = ''
		if cc := address.get('country_code'):
			cc = cc.upper()
			if include_flag:
				flag = ''.join(chr(ord(c) + 127397) for c in cc)
				cc_str = f'{cc}{flag}'
			else:
				cc_str = f'{cc}'
		return f'{area} {cc_str}'


class SmartBeaconing:
	"""Class to handle SmartBeaconing logic."""

	def __init__(self, cfg):
		self.cfg = cfg
		self.last_beacon_time = 0
		self.last_course = 0
		self.is_moving = False
		self.initialized = False
		self.stop_time = 0
		self.sb_fspd = self.cfg.smartbeaconing_fast_speed
		self.sb_frat = self.cfg.smartbeaconing_fast_rate
		self.sb_sspd = self.cfg.smartbeaconing_slow_speed
		self.sb_srat = self.cfg.smartbeaconing_slow_rate
		self.sb_mtt = self.cfg.smartbeaconing_min_turn_time
		self.sb_mta = self.cfg.smartbeaconing_min_turn_angle
		self.sb_tsl = self.cfg.smartbeaconing_turn_slope
		self.symbt = self.cfg.symbol_table
		self.symb = self.cfg.symbol

	def _calculate_rate(self, spd_kmh):
		"""Calculate beacon rate based on speed and determine symbols."""
		if spd_kmh >= self.sb_fspd:
			return self.sb_frat, '\\', '>'
		if spd_kmh <= self.sb_sspd:
			return self.sb_srat, '/', '('
		rate = int(self.sb_srat - ((spd_kmh - self.sb_sspd) * (self.sb_srat - self.sb_frat) / (self.sb_fspd - self.sb_sspd)))
		return rate, '/', '>'

	def _check_turn(self, cse, spd_kmh):
		"""Check if a turn is detected."""
		if not self.is_moving:
			return False, 0.0, 0.0
		heading_change = abs(cse - self.last_course)
		if heading_change > 180:
			heading_change = 360 - heading_change
		turn_threshold = self.sb_mta + (self.sb_tsl / (spd_kmh if spd_kmh > 0 else 1))
		return heading_change > turn_threshold, heading_change, turn_threshold

	def should_send(self, gps_data):
		"""Determine if a beacon should be sent based on GPS data."""
		if not gps_data:
			return False
		_, _, _, _, spd, cse = gps_data
		now = time.time()
		spd_kmh = int(APRSConverter.spd_to_kmh(spd))
		if spd_kmh > 5 or self.is_moving:
			_, self.symbt, self.symb = self._calculate_rate(spd_kmh)
		else:
			self.symbt, self.symb = self.cfg.symbol_table, self.cfg.symbol
		if not self.initialized:
			self.initialized = True
			self.last_beacon_time = now
			self.last_course = cse
			return False
		spd_kmh = int(APRSConverter.spd_to_kmh(spd))
		if self.is_moving:
			if spd_kmh <= 5:
				if not self.stop_time:
					self.stop_time = now
				if now - self.stop_time > 900:
					self.is_moving = False
					self.stop_time = 0
					self.symbt = self.cfg.symbol_table
					self.symb = self.cfg.symbol
					logging.info('SmartBeaconing disabled: Stopped moving.')
					return False
			else:
				self.stop_time = 0
			rate, self.symbt, self.symb = self._calculate_rate(spd_kmh)
			turn_detected, heading_change, turn_threshold = self._check_turn(cse, spd_kmh)
			time_since_last = now - self.last_beacon_time
			should_send = False
			if turn_detected and time_since_last > self.sb_mtt:
				logging.debug('SmartBeaconing: Turn detected (Heading difference: %.1f, Threshold: %.1f)', heading_change, turn_threshold)
				should_send = True
			elif time_since_last > rate:
				logging.debug('SmartBeaconing: Rate expired (Rate: %d, Speed: %d)', rate, spd_kmh)
				should_send = True
			if should_send:
				self.last_beacon_time = now
				self.last_course = cse
			return should_send
		else:
			if spd_kmh > 5:
				self.is_moving = True
				_, self.symbt, self.symb = self._calculate_rate(spd_kmh)
				self.stop_time = 0
				logging.info('SmartBeaconing enabled: Movement detected.')
				self.last_beacon_time = now
				self.last_course = cse
				return True
			return False


class SystemStats:
	"""Class to handle system statistics."""

	def __init__(self, cfg):
		self.cfg = cfg
		self._cache = {}
		self._history_window = 60
		self._temp_history = deque(maxlen=self._history_window)
		self._mem_history = deque(maxlen=self._history_window)
		self._mmdvmhost_mtime: float = 0.0
		self._mmdvmhost_raw_config: dict = {}
		self._cpu_history = deque(maxlen=self._history_window)

	def _get_cached(self, key, func, ttl=10, default=None):
		"""Get cached data."""
		now = time.time()
		if key in self._cache:
			val, ts = self._cache[key]
			if now - ts < ttl:
				return val
		try:
			val = func()
		except Exception as e:
			logging.error('Unexpected error in %s: %s', key, e)
			val = default
		self._cache[key] = (val, now)
		return val

	def _fetch_raw_cpu_temp(self):
		"""Fetch raw CPU temperature."""
		return psutil.sensors_temperatures()['cpu_thermal'][0].current

	def _fetch_raw_cpu_load(self):
		"""Fetch raw CPU load."""
		return psutil.cpu_percent()

	def _fetch_raw_vram_used(self):
		"""Fetch raw memory usage."""
		return psutil.virtual_memory().used + psutil.swap_memory().used

	def _prune_history(self, history, now, window=None):
		"""Prune old entries from history."""
		win = window or self._history_window
		while history and history[0][0] < now - win:
			history.popleft()

	def _record_history(self, history, value, now, window=None):
		"""Records historical data points."""
		win = window or self._history_window
		history.append((now, value))
		self._prune_history(history, now, win)

	def _update_history(self, history, fetch_func, now):
		"""Update historical data points."""
		try:
			self._record_history(history, fetch_func(), now)
		except Exception:
			pass

	def _calculate_average(self, history):
		"""Calculate average of historical data points."""
		if history:
			return sum(v for _, v in history) / len(history)
		return None

	def _calculate_uptime(self):
		"""Calculate human-readable uptime."""
		import humanize

		uptime_seconds = dt.datetime.now(dt.UTC).timestamp() - psutil.boot_time()
		uptime = dt.timedelta(seconds=uptime_seconds)
		u_str = humanize.precisedelta(uptime, minimum_unit='seconds', format='%0.0f')
		for pattern, repl in [
			(r' years?', 'y'),
			(r' months?', 'mo'),
			(r' days?', 'd'),
			(r' hours?', 'h'),
			(r' minutes?', 'm'),
			(r' seconds?', 's'),
			(r' and|,', ''),
			(r' ', ''),
		]:
			u_str = re.sub(pattern, repl, u_str)
		return f'up {u_str}'

	def _calculate_traffic(self):
		"""Calculate network traffic info from vnstat."""
		import humanize

		try:
			output = subprocess.check_output(['vnstat', '--json', 'f', '1'], text=True)
			data = json.loads(output)
			best_rx, best_tx, max_total, found = 0, 0, -1, False
			if data.get('interfaces'):
				for iface in data['interfaces']:
					fiveminute_traffic = iface.get('traffic', {}).get('fiveminute')
					if fiveminute_traffic:
						net = re.sub(r'\d+$', '', iface.get('name', ''))
						last_entry = fiveminute_traffic[-1]
						rx_bytes, tx_bytes = last_entry.get('rx', 0), last_entry.get('tx', 0)
						total = rx_bytes + tx_bytes
						if total > max_total:
							max_total, best_rx, best_tx, found = total, rx_bytes, tx_bytes, True
			if found:
				rxtx = humanize.naturalsize(best_rx + best_tx).replace(' ', '')
				return f'{net} {rxtx}'
		except Exception as e:
			logging.debug('Could not fetch vnstat 5-min traffic: %s', e)
		return ''

	def update_metrics(self):
		"""Unified method to calculate and update system metrics."""
		now = time.time()
		self._update_history(self._temp_history, self._fetch_raw_cpu_temp, now)
		self._update_history(self._cpu_history, self._fetch_raw_cpu_load, now)
		self._update_history(self._mem_history, self._fetch_raw_vram_used, now)
		self._cache['uptime'] = (self._calculate_uptime(), now)
		self._cache['traffic_info'] = (self._calculate_traffic(), now)
		try:
			self._cache['storage_used'] = (sum(psutil.disk_usage(p.mountpoint).used for p in psutil.disk_partitions(all=False)), now)
		except Exception:
			pass

	def _get_stat_property(self, history, fetch_func, cache_key, scale=1):
		"""Get historical data property."""
		avg = self._calculate_average(history)
		if avg is not None:
			return int(avg * scale)
		return self._get_cached(cache_key, lambda: int(fetch_func() * scale), ttl=5, default=0)

	@property
	def avg_temp(self):
		"""Get CPU temperature in degC."""
		return self._get_stat_property(self._temp_history, self._fetch_raw_cpu_temp, 'avg_temp', 10)

	@property
	def avg_cpu(self):
		"""Get CPU load in percent."""
		return self._get_stat_property(self._cpu_history, self._fetch_raw_cpu_load, 'avg_cpu', 10)

	@property
	def avg_vram(self):
		"""Get used memory in bits."""
		return self._get_stat_property(self._mem_history, self._fetch_raw_vram_used, 'avg_vram')

	@property
	def storage_used(self):
		"""Get used disk space in bits."""
		return self._get_cached(
			'storage_used', lambda: sum(psutil.disk_usage(p.mountpoint).used for p in psutil.disk_partitions(all=False)), ttl=60, default=0
		)

	@property
	def uptime(self):
		"""Get system uptime in a human-readable format."""
		return self._get_cached('uptime', self._calculate_uptime, ttl=60, default='')

	@property
	def traffic_info(self):
		"""Get network traffic info from vnstat."""
		return self._get_cached('traffic_info', self._calculate_traffic, ttl=300, default='')

	@property
	def os_info(self):
		"""Get operating system information."""

		def _fetch():
			os_name = ''
			try:
				info = platform.freedesktop_os_release()
				vendor = info.get('ID_LIKE', info.get('ID', '')).title()
				version = info.get('DEBIAN_VERSION_FULL') or info.get('VERSION_ID', '')
				codename = info.get('VERSION_CODENAME', '')
				os_name = ' '.join(filter(None, [vendor, version, f'({codename})' if codename else None]))
			except (AttributeError, OSError):
				os_name = platform.platform()
			hardware_model = ''
			if os.path.exists('/sys/firmware/devicetree/base/model'):
				try:
					with open('/sys/firmware/devicetree/base/model', 'r') as f_model:
						model_from_dt = f_model.read().strip('\x00').strip()
						if model_from_dt and ('Raspberry Pi' in model_from_dt or 'Orange Pi' in model_from_dt or 'Banana Pi' in model_from_dt):
							hardware_model = model_from_dt
				except Exception as e:
					logging.debug('Could not read /sys/firmware/devicetree/base/model: %s', e)
			if not hardware_model and os.path.exists('/proc/cpuinfo'):
				with open('/proc/cpuinfo', 'r') as f_cpuinfo:
					cpuinfo_content = f_cpuinfo.read()
					model_match = re.search(r'^Model\s*:\s*(.*)$', cpuinfo_content, re.MULTILINE | re.IGNORECASE)
					if model_match:
						hw_model_raw = model_match.group(1).strip()
						if 'Raspberry Pi' in hw_model_raw or 'Banana Pi' in hw_model_raw:
							hardware_model = hw_model_raw
			kernel_ver = ''
			try:
				sysname = platform.system()
				release = platform.release()
				version_str = platform.version()
				build_no = version_str.split()[0] if version_str else ''
				rel_ver = re.match(r'^[\d.]+', release).group() if re.match(r'^[\d.]+', release) else release
				rel_info = ''.join(filter(None, [rel_ver, build_no]))
				raw_machine = platform.machine()
				arch_map = {
					'aarch64': 'arm64',
					'armv8l': 'armhf',
					'armv7l': 'armhf',
					'armv6l': 'armhf',
					'armv5tejl': 'arm',
					'x86_64': 'amd64',
					'i386': 'x86',
					'i686': 'x86',
					'mips': 'mips',
					'mipsel': 'mipsel',
					'powerpc': 'ppc',
					'ppc64': 'ppc64',
					'ppc64le': 'ppc64le',
					'riscv64': 'riscv64',
					's390x': 's390x',
				}
				machine = arch_map.get(raw_machine, raw_machine)
				kernel_ver = ' '.join(filter(None, [sysname, rel_info, machine]))
			except Exception as e:
				logging.error('Unexpected error: %s', e)
			return f'{", ".join(filter(None, [hardware_model, kernel_ver, os_name]))}'

		return self._get_cached('os_info', _fetch, ttl=3600, default='')

	@property
	def mmdvm_info(self):
		"""Get MMDVM configured frequency and color code."""
		return self._get_cached('mmdvm_all', self._fetch_mmdvm_all, ttl=3600, default={}).get('info', '')

	@property
	def mmdvm_phg(self):
		"""Get PHG code from MMDVMHost configuration."""
		return self._get_cached('mmdvm_all', self._fetch_mmdvm_all, ttl=3600, default={}).get('phg', '')

	@staticmethod
	def _calc_phg(p_val, h_val, g_val, d_val):
		"""Helper to calculate PHG string from power, height, gain, and direction."""
		try:
			p = min(9, int(math.sqrt(float(p_val or 0))))
			h_val_f = float(h_val or 0)
			h_idx = int(math.log2(max(10, h_val_f) / 10))
			h = chr(48 + max(0, min(9, h_idx)))
			g = min(9, int(float(g_val or 0)))
			d = min(8, int(float(d_val or 0)) // 45)
			return f'PHG{p}{h}{g}{d}'
		except (ValueError, TypeError, ZeroDivisionError):
			return ''

	def _fetch_mmdvm_all(self):
		"""Unified fetch for MMDVM info and PHG from MMDVMHost configuration."""
		import humanize

		phg_str = self._calc_phg(self.cfg.phg_power, self.cfg.phg_height, self.cfg.phg_gain, self.cfg.phg_direction)
		mmdvm_file_path = self.cfg.mmdvmhost_file
		if not (os.path.isfile(mmdvm_file_path) and os.access(mmdvm_file_path, os.R_OK)):
			logging.debug('MMDVMHost file not found or not readable: %s', self.cfg.mmdvmhost_file)
			return {'info': '', 'phg': phg_str}
		current_mtime = os.path.getmtime(mmdvm_file_path)
		if current_mtime == self._mmdvmhost_mtime and self._mmdvmhost_raw_config:
			conf = self._mmdvmhost_raw_config
		else:
			conf = {}
			self._mmdvmhost_mtime = current_mtime
		section = 'GLOBAL'
		try:
			with open(mmdvm_file_path, 'r', encoding='utf-8', errors='replace') as f:
				for line in f:
					line = line.strip()
					if not line or line.startswith(('#', ';', '!')):
						continue
					if line.startswith('[') and ']' in line:
						section = line[1 : line.find(']')].strip().upper()
					elif '=' in line:
						parts = line.split('=', 1)
						key = parts[0].strip()
						val = parts[1].split('#', 1)[0].split(';', 1)[0].strip()
						conf[f'{section}:{key}'] = val
						if key not in conf:
							conf[key] = val
			self._mmdvmhost_raw_config = CaseInsensitiveDict(conf)
		except OSError as e:
			logging.debug('Could not read MMDVMHost file %s: %s', self.cfg.mmdvmhost_file, e)
			return {'info': '', 'phg': phg_str}
		try:
			rx_f = int(conf.get('RXFrequency', 0))
			tx_f = int(conf.get('TXFrequency', 0))
			tx_str = humanize.metric(tx_f, 'Hz', precision=len(str(tx_f).rstrip('0')) or 1)
			offset = rx_f - tx_f
			shift = f'({"+" if offset > 0 else ""}{humanize.metric(offset, "Hz", precision=2)})' if offset != 0 else None
		except (ValueError, TypeError):
			tx_str, shift = '', None
		mmode_parts = []
		if conf.get('FM:Enable') == '1':
			fm_ct = conf.get('FM:CTCSSFrequency', 0)
			mmode_parts.append(f'NFM_CT{fm_ct}Hz')
		if conf.get('DMR:Enable') == '1' and conf.get('DMR:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			cc = f'C{conf.get("DMR:ColorCode")}'
			s1 = 'T1' if conf.get('Slot1') == '1' else ''
			s2 = 'T2' if conf.get('Slot2') == '1' else ''
			mmode_parts.append(f'DMR_{cc}{s1}{s2}')
		if conf.get('D-STAR:Enable') == '1' and conf.get('D-STAR:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			ds_module = conf.get('D-STAR:Module')
			mmode_parts.append(f'D*_{ds_module}')
		if conf.get('NXDN:Enable') == '1' and conf.get('NXDN:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			nx_ran = conf.get('NXDN:RAN')
			mmode_parts.append(f'NXDN_{nx_ran}')
		if conf.get('P25:Enable') == '1' and conf.get('P25:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			p25_nac = conf.get('P25:NAC')
			mmode_parts.append(f'P25_{p25_nac}')
		if conf.get('M17:Enable') == '1' and conf.get('M17:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			m17_can = conf.get('M17:CAN')
			mmode_parts.append(f'M17_{m17_can}')
		if conf.get('SystemFusion:Enable') == '1' and conf.get('SystemFusion:SelfOnly', conf.get('SelfOnly', 1)) == '0':
			mmode_parts.append('C4FM_PUB')
		if conf.get('POCSAG:Enable') == '1':
			po_freq = int(conf.get('POCSAG:Frequency', 0))
			po_tx = humanize.metric(po_freq, 'Hz', precision=len(str(po_freq).rstrip('0')) or 1)
			mmode_parts.append(f'PAGER_{po_tx}')
		mmode = ', '.join(filter(None, mmode_parts))
		info_str = ' '.join(filter(None, [tx_str, shift, mmode]))
		if not phg_str:
			phg_str = self._calc_phg(conf.get('Power', 0), conf.get('Height', 0), conf.get('Gain', 3), conf.get('Direction', 0))
		return {'info': info_str, 'phg': phg_str}


class ScheduledMessageHandler:
	"""Class to handle sending scheduled messages."""

	def __init__(self, cfg, gps_handler):
		self.cfg = cfg
		self.gps_handler = gps_handler
		self.tracking = PersistentDict(self.cfg.msg_tracking_file)
		self.messages = []
		self.sequences = PersistentDict(f'{self.cfg.lib_dir}/msg_sequences.json')
		self._init_messages()

	def _init_messages(self):
		"""Initialize scheduled messages."""
		self.messages = []
		tz_cst = ZoneInfo('America/Costa_Rica')
		tz_utc = ZoneInfo('UTC')
		tz_myt = ZoneInfo('Asia/Kuala_Lumpur')
		definitions = [
			('aprsphnet_enabled', 'APRSPHNet', None, None, 'APRSPH', 'NET', '#{}', tz_utc),
			('aprsm7cov_enabled', 'M7COVWWAPRSCI', None, None, 'M7COV', 'M7COV-CHECKIN', '#{}', tz_utc),
			('aprssares_enabled', 'APRSTuesday', 1, None, '9M4CSR', 'CQ SARES', '#{}', tz_utc),
			('aprsmx_enabled', 'APRSWednesday', 2, None, 'XE1JMB-10', 'CQ APRSMX', '#{}', tz_utc),
			('aprsthursdaycr_enabled', 'APRSThursdayCR', 3, None, 'TICANET', 'APRSDAY', None, tz_cst),
			('aprsthursday_enabled', 'APRSThursday', 3, None, 'APRSPH', 'HOTG', '#{}', tz_utc),
			('aprsfridaykv50s_enabled', 'APRSFridayKV50S', 4, None, '9W4GTS', 'CQ KV50S', '#{}', tz_utc),
			('aprsaturday_enabled', 'APRSaturday', 5, None, '9M4GHZ', 'CQ DXMY', '#{}', tz_utc),
			('aprshamfinity_enabled', 'APRSunday', 6, None, '9M4GKS', 'CQ HAMFINITY', '#{}', tz_utc),
			('aprspktnet_enabled', 'PKTNet', 6, None, 'PKTNET', 'CHECK', None, tz_utc),
			('aprsmysunday_enabled', 'APRSMYSunday', 6, None, 'APRSMY', 'CHECK', '#{}', tz_myt),
			('aprsmatutina_enabled', 'RevistaMatutina', 6, 2, 'TICANET', 'CQ MATUTINA', None, tz_cst),
		]
		for attr, name, weekday, weekmonth, addrcall, command, message, tz in definitions:
			if getattr(self.cfg, attr, False):
				senders = [None]
				if self.cfg.additional_sender:
					senders.extend(self.cfg.additional_sender)
				for sender in senders:
					self.messages.append(
						{
							'name': name,
							'weekday': weekday,
							'weekmonth': weekmonth,
							'addrcall': addrcall,
							'cmd': command,
							'msg': message.format(name) if message else None,
							'tz': tz,
							'from_call': sender,
						}
					)

	def _get_tracking_key(self, msg_info) -> str:
		"""Generate unique tracking key for message."""
		source = msg_info['from_call'] or self.cfg.from_call
		return f'{msg_info["name"]},{source},{msg_info["addrcall"]}'

	async def _is_due(self, msg_info) -> bool:
		"""Return True if the message described by *msg_info* should be sent now."""
		now = dt.datetime.now(msg_info['tz'])
		if msg_info['weekday'] is not None and now.weekday() != msg_info['weekday']:
			return False
		if msg_info['weekmonth'] is not None and (now.day - 1) // 7 + 1 != msg_info['weekmonth']:
			return False
		today = now.strftime('%Y-%m-%d')
		tracking_key = self._get_tracking_key(msg_info)
		last_sent = self.tracking.get(tracking_key)
		return not (last_sent and last_sent.startswith(today))

	async def send_all(self, aprs_sender, gps_data=None):
		"""Send all due scheduled messages."""
		due_messages = [m for m in self.messages if await self._is_due(m)]
		if not due_messages:
			return False
		for msg_info in due_messages:
			tracking_key = self._get_tracking_key(msg_info)
			self.tracking[tracking_key] = dt.datetime.now(msg_info['tz']).isoformat()
		self.tracking.flush()

		async def _sequential_sender():
			for msg_info in due_messages:
				await self._send_one_with_delay(aprs_sender, msg_info, gps_data=gps_data)

		asyncio.create_task(_sequential_sender())
		return True

	async def _send_one_with_delay(self, aprs_sender, msg_info, gps_data=None):
		"""Perform ``_send_one`` after a random pause"""
		delay = random.randint(30, 180)
		logging.debug('Delaying scheduled message "%s" for %d seconds', msg_info.get('name'), delay)
		await asyncio.sleep(delay)
		if await self._send_one(aprs_sender, gps_data=gps_data, **msg_info):
			tracking_key = self._get_tracking_key(msg_info)
			self.tracking[tracking_key] = dt.datetime.now(msg_info['tz']).isoformat()
			self.tracking.flush()

	async def _send_one(self, aprs_sender, name, addrcall, cmd, msg, from_call=None, gps_data=None, **kwargs):
		"""Send a single scheduled message to APRS-IS if it's due."""
		loc_data, _ = gps_data if gps_data else (None, None)
		_, lat, lon, _, _, _ = loc_data
		gridsquare = APRSConverter.latlon_to_grid(lat, lon)
		source = from_call or self.cfg.from_call
		seq_key = f'{source}:{addrcall}'
		seq = (self.sequences.get(seq_key, 0) + 1) % 100000
		if seq == 0:
			seq = 1
		self.sequences[seq_key] = seq
		self.sequences.flush()
		app_id = '/'.join(self.cfg.app_name.split('/')[:2])
		message = f'{cmd}'
		if msg is not None:
			message += f' {msg} from {gridsquare} via {app_id}'[:67]
		path_str = ''
		if from_call:
			path_str = f',{self.cfg.from_call}*,qAR,{self.cfg.from_call}'
		payload = f'{source}>{self.cfg.to_call}{path_str}::{addrcall:9s}:{message}{{{seq:05d}'
		try:
			parsed = aprslib.parse(payload)
			if await aprs_sender.send_packet(payload, name):
				tg_msg = f'<u>Message {name}</u>\n\n<b>From</b>: {parsed["from"]}'
				wa_msg = f'_Message {name}_\n\n*From*: {parsed["from"]}'
				sg_msg = f'Message {name}\n\nFrom: {parsed["from"]}'
				if parsed.get('via'):
					tg_msg += f'\n<b>via</b>: {parsed["via"]}'
					wa_msg += f'\n*via*: {parsed["via"]}'
					sg_msg += f'\nvia: {parsed["via"]}'
				path_list = parsed.get('path')
				if path_list:
					tg_msg += f'\n<b>Path</b>: {", ".join(path_list)}'
					wa_msg += f'\n*Path*: {", ".join(path_list)}'
					sg_msg += f'\nPath: {", ".join(path_list)}'
				tg_msg += f'\n<b>To</b>: {parsed["addresse"]}\n<b>Text</b>: {parsed["message_text"]}'
				wa_msg += f'\n*To*: {parsed["addresse"]}\n*Text*: {parsed["message_text"]}'
				sg_msg += f'\nTo: {parsed["addresse"]}\nText: {parsed["message_text"]}'
				if parsed.get('msgNo'):
					tg_msg += f'\n<b>ID</b>: {parsed["msgNo"]}'
					wa_msg += f'\n*ID*: {parsed["msgNo"]}'
					sg_msg += f'\nID: {parsed["msgNo"]}'
				await aprs_sender.tg_logger.log(tg_msg, tid=self.cfg.telegram_msg_tid)
				await aprs_sender.wa_logger.log(wa_msg)
				await aprs_sender.sg_logger.log(sg_msg)
				return True
		except APRSParseError as err:
			logging.error('APRS packet parsing error at %s: %s', name, err)
		return False


class TelegramLogger:
	"""Class to handle logging to Telegram."""

	def __init__(self, cfg):
		self.cfg = cfg
		self.enabled = cfg.telegram_enabled
		self.bot = None
		self.logger = logging.getLogger('RasPiAPRS.TelegramLogger')
		if not self.enabled:
			return
		self.token = cfg.telegram_token
		self.chat_id = cfg.telegram_cid
		if not self.token or not self.chat_id:
			self.logger.error('Telegram token or chat ID is missing. Disabling Telegram logging.')
			self.enabled = False
			return
		import telegram

		self.bot = telegram.Bot(self.token)
		self.tid = cfg.telegram_tid
		self.loc_tid = cfg.telegram_loc_tid

	async def __aenter__(self):
		"""Enter the asynchronous context."""
		return self

	async def __aexit__(self, exc_type, exc_val, exc_tb):
		"""Exit the asynchronous context and stop live location."""
		if self.enabled and self.bot:
			await self.stop_location()

	async def _call_with_retry(self, func, *args, **kwargs):
		"""Retry Telegram API calls with exponential backoff."""
		import telegram

		max_retries = 3
		delay = 1
		for attempt in range(max_retries):
			try:
				return await func(*args, **kwargs)
			except (telegram.error.NetworkError, telegram.error.TimedOut) as e:
				if attempt == max_retries - 1:
					raise
				self.logger.warning('Telegram API error (attempt %d/%d): %s. Retrying in %ds...', attempt + 1, max_retries, e, delay)
				await asyncio.sleep(delay)
				delay *= 2

	async def log(self, tg_message: str, lat: float = 0.0, lon: float = 0.0, cse: float = 0.0, tid: int | None = None):
		"""Send log message and optionally location to Telegram channel."""
		if not self.enabled or not self.bot:
			return
		try:
			if lat != 0 and lon != 0:
				await self._update_location(lat, lon, cse)
			message = f'{tg_message}\n\n<code>{self.cfg.app_name}</code>'
			msg_kwargs = {
				'chat_id': self.chat_id,
				'text': message,
				'parse_mode': 'HTML',
				'link_preview_options': {'is_disabled': True, 'prefer_small_media': True, 'show_above_text': True},
			}
			current_tid = tid if tid is not None else self.tid
			if current_tid:
				msg_kwargs['message_thread_id'] = current_tid
			msg = await self._call_with_retry(self.bot.send_message, **msg_kwargs)
			self.logger.info('Sent message to Telegram: %s/%s/%s', msg.chat_id, msg.message_thread_id, msg.message_id)
		except Exception as e:
			self.logger.error('Failed to send message to Telegram: %s', e)

	def _read_tg_loc_id(self):
		"""Reads location message ID and start time from file."""
		if not os.path.exists(self.cfg.tg_loc_id_file):
			return None, None
		try:
			with open(self.cfg.tg_loc_id_file, 'r') as f:
				parts = f.read().split(':')
				msg_id = int(parts[0])
				start_time = float(parts[1]) if len(parts) > 1 else time.time()
				return msg_id, start_time
		except (OSError, ValueError, IndexError) as e:
			self.logger.warning('Could not read or parse location ID file: %s', e)
			return None, None

	def _write_tg_loc_id(self, msg_id, start_time):
		"""Writes location message ID and start time to file."""
		try:
			with open(self.cfg.tg_loc_id_file, 'w') as f:
				f.write(f'{msg_id}:{start_time}')
		except OSError as e:
			self.logger.error('Failed to save location ID: %s', e)

	def _remove_tg_loc_id_file(self):
		"""Removes the location ID file."""
		if os.path.exists(self.cfg.tg_loc_id_file):
			try:
				os.remove(self.cfg.tg_loc_id_file)
			except OSError as e:
				self.logger.error('Failed to remove location ID file: %s', e)

	async def _update_location(self, lat, lon, cse):
		"""Update or send live location."""
		loc_msg_id, start_time = self._read_tg_loc_id()
		if loc_msg_id and start_time and await self._try_edit_live_location(loc_msg_id, start_time, lat, lon, cse):
			return
		await self._send_new_live_location(lat, lon, cse)

	async def _try_edit_live_location(self, msg_id, start_time, lat, lon, cse):
		"""Attempt to edit an existing live location message."""
		try:
			edit_kwargs = {
				'chat_id': self.chat_id,
				'message_id': msg_id,
				'latitude': lat,
				'longitude': lon,
				'heading': cse if cse > 0 else None,
				'live_period': int(time.time() - start_time + 86400),
			}
			eloc = await self._call_with_retry(self.bot.edit_message_live_location, **edit_kwargs)
			self.logger.info('Edited location in Telegram: %s/%s', eloc.chat_id, eloc.message_id)
			return True
		except Exception as e:
			if 'message is not modified' in str(e):
				self.logger.debug('Live location not modified.')
				return True
			self.logger.warning('Failed to edit location in Telegram: %s. Sending a new one.', e)
			return False

	async def _send_new_live_location(self, lat, lon, cse):
		"""Send a new live location message."""
		try:
			loc_kwargs = {'chat_id': self.chat_id, 'latitude': lat, 'longitude': lon, 'heading': cse if cse > 0 else None, 'live_period': 86400}
			if self.loc_tid:
				loc_kwargs['message_thread_id'] = self.loc_tid
			elif self.tid:
				loc_kwargs['message_thread_id'] = self.tid
			loc = await self._call_with_retry(self.bot.send_location, **loc_kwargs)
			self.logger.info('Sent location to Telegram: %s/%s/%s', loc.chat_id, loc.message_thread_id, loc.message_id)
			self._write_tg_loc_id(loc.message_id, time.time())
		except Exception as e:
			self.logger.error('Failed to send new location to Telegram: %s', e)

	async def stop_location(self):
		"""Stop live location sharing."""
		if not self.enabled or not self.bot:
			return
		tg_loc_id, _ = self._read_tg_loc_id()
		if not tg_loc_id:
			return
		try:
			await self._call_with_retry(self.bot.stop_message_live_location, chat_id=self.chat_id, message_id=tg_loc_id)
			self.logger.info('Stopped live location in Telegram: %s/%s', self.chat_id, tg_loc_id)
		except Exception as e:
			self.logger.warning('Failed to stop live location in Telegram: %s', e)
		finally:
			self._remove_tg_loc_id_file()


class WhatsAppLogger:
	"""Class to handle sending WhatsApp messages via CallMeBot API."""

	def __init__(self, cfg):
		self.cfg = cfg
		self.enabled = cfg.whatsapp_enabled
		self.number = cfg.whatsapp_number
		self.apikey = cfg.whatsapp_apikey
		self.logger = logging.getLogger('RasPiAPRS.WhatsAppLogger')
		if not self.enabled:
			return
		if not self.number or not self.apikey:
			self.logger.error('WhatsApp number or API key is missing. Disabling WhatsApp logging.')
			self.enabled = False
			return

	async def __aenter__(self):
		"""Enter the asynchronous context."""
		return self

	async def __aexit__(self, exc_type, exc_val, exc_tb):
		"""Exit the asynchronous context."""

	async def log(self, message: str):
		"""Send a formatted message to WhatsApp via CallMeBot API."""
		if not self.enabled:
			return False
		clean_number = f'+{re.sub(r"\D", "", self.number)}'
		if not clean_number:
			self.logger.error('WhatsApp number is invalid. Cannot send message.')
			return False
		import urllib.parse

		encoded_message = urllib.parse.quote_plus(f'{message}\n\n`{self.cfg.app_name}`')
		api_url = f'https://api.callmebot.com/whatsapp.php?phone={clean_number}&apikey={self.apikey}&text={encoded_message}'
		try:
			async with aiohttp.ClientSession() as session, session.get(api_url) as response:
				response_text = await response.text()
				response_text = re.sub(r'<[^>]+>', '', response_text).strip()
				if response.status == 200:
					self.logger.info('Successfully sent WhatsApp message via CallMeBot API (Status: %d, Response: %s)', response.status, response_text)
					return True
				else:
					self.logger.error('Failed to send WhatsApp message via CallMeBot API (Status: %d, Response: %s)', response.status, response_text)
					return False
		except Exception as e:
			self.logger.error('Error sending WhatsApp message via CallMeBot API: %s', e)
			return False


class SignalLogger:
	"""Class to handle sending Signal messages via CallMeBot API."""

	def __init__(self, cfg):
		self.cfg = cfg
		self.enabled = cfg.signal_enabled
		self.number = cfg.signal_number
		self.apikey = cfg.signal_apikey
		self.logger = logging.getLogger('RasPiAPRS.SignalLogger')
		if not self.enabled:
			return
		if not self.number or not self.apikey:
			self.logger.error('Signal number or API key is missing. Disabling Signal logging.')
			self.enabled = False
			return

	async def __aenter__(self):
		"""Enter the asynchronous context."""
		return self

	async def __aexit__(self, exc_type, exc_val, exc_tb):
		"""Exit the asynchronous context."""

	async def log(self, message: str):
		"""Send a formatted message to Signal via CallMeBot API."""
		if not self.enabled:
			return False
		uuid_pattern = r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'
		if re.fullmatch(uuid_pattern, self.number):
			clean_number = self.number
		else:
			clean_number = f'+{re.sub(r"\D", "", self.number)}'
		if not clean_number:
			self.logger.error('Signal number is invalid. Cannot send message.')
			return False
		import urllib.parse

		encoded_message = urllib.parse.quote_plus(f'{message}\n\n{self.cfg.app_name}')
		api_url = f'https://signal.callmebot.com/signal/send.php?phone={clean_number}&apikey={self.apikey}&text={encoded_message}'
		try:
			async with aiohttp.ClientSession() as session, session.get(api_url) as response:
				response_text = await response.text()
				response_text = re.sub(r'<[^>]+>', '', response_text).strip()
				if response.status == 200:
					self.logger.info('Successfully sent Signal message via CallMeBot API:  (Status: %d, Response: %s)', response.status, response_text)
					return True
				else:
					self.logger.error('Failed to send Signal message via CallMeBot API (Status: %d, Response: %s)', response.status, response_text)
					return False
		except Exception as e:
			self.logger.error('Error sending Signal message via CallMeBot API: %s', e)
			return False


class APRSSender:
	"""Class to handle APRS connection and packet sending."""

	def __init__(self, cfg, tg_logger, wa_logger, sg_logger, sys_stats, gps_handler, geolocation, telem_seq):
		self.cfg = cfg
		self.tg_logger = tg_logger
		self.wa_logger = wa_logger
		self.sg_logger = sg_logger
		self.sys_stats = sys_stats
		self.gps_handler = gps_handler
		self.geolocation = geolocation
		self.ais = None
		self.telem_seq = telem_seq
		self._queue = multiprocessing.Queue()
		self._out_queue = multiprocessing.Queue()
		self._ack_queue = multiprocessing.Queue()
		self._consumer_proc = None
		self._aprsis_server_idx = 0

	async def __aenter__(self):
		"""Enter the asynchronous context."""
		return self

	async def __aexit__(self, exc_type, exc_val, exc_tb):
		"""Exit the asynchronous context and close resources."""
		self.close()

	def _get_timestamps(self, source_time: dt.datetime | None = None) -> tuple[str, str]:
		"""Generate APRS and ISO8601 timestamps."""
		ctime = source_time or dt.datetime.now(dt.UTC)
		return ctime.strftime('%d%H%Mz'), ctime.astimezone().isoformat(timespec='seconds')

	async def connect(self):
		"""Establish connection to APRS-IS with retries."""
		if self.ais:
			with contextlib.suppress(Exception):
				self.ais.close()
			self.ais = None
		loop = asyncio.get_running_loop()
		max_retries_per_server = 5
		total_server_attempts = 0
		while total_server_attempts < len(self.cfg.aprsis_servers) * max_retries_per_server:
			c_svr = self.cfg.aprsis_servers[self._aprsis_server_idx]
			logging.info(
				'Connecting to APRS-IS server %s:%d (attempt %d/%d) as %s',
				c_svr,
				self.cfg.aprsis_port,
				(total_server_attempts % max_retries_per_server) + 1,
				max_retries_per_server,
				self.cfg.from_call,
			)
			try:
				self.ais = aprslib.IS(callsign=self.cfg.from_call, passwd=self.cfg.aprs_passcode, host=c_svr, port=self.cfg.aprsis_port)
				logging.debug('Attempting connect to APRS-IS %s', self.ais.server)
				await loop.run_in_executor(None, self.ais.connect)
				if not getattr(self.ais, '_connected', False):
					raise APRSConnectionError('Failed to verify connection state after connect.')
				if self.cfg.aprsis_filter:
					await loop.run_in_executor(None, self.ais.set_filter, self.cfg.aprsis_filter)
					logging.info('APRS-IS filter set to: %s', self.cfg.aprsis_filter)
				if self.ais._connected:
					logging.info('Connected to APRS-IS server %s:%d as %s', self.ais.server[0], self.ais.server[1], self.ais.callsign)
					return
			except APRSConnectionError as err:
				logging.warning(
					'APRS connection error to %s:%d (attempt %d/%d): %s',
					c_svr,
					self.cfg.aprsis_port,
					(total_server_attempts % max_retries_per_server) + 1,
					max_retries_per_server,
					err,
				)
			except Exception as e:
				logging.error(
					'Unexpected error connecting to %s:%d (attempt %d/%d): %s',
					c_svr,
					self.cfg.aprsis_port,
					(total_server_attempts % max_retries_per_server) + 1,
					max_retries_per_server,
					e,
					exc_info=True,
				)
			finally:
				if self.ais:
					with contextlib.suppress(Exception):
						self.ais.close()
					self.ais = None
			total_server_attempts += 1
			if total_server_attempts % max_retries_per_server == 0:
				self._aprsis_server_idx = (self._aprsis_server_idx + 1) % len(self.cfg.aprsis_servers)
				logging.info('Cycling to next APRS-IS server.')
			await asyncio.sleep(5)
		logging.critical('All attempts to connect to any APRS-IS server failed, exiting.')
		sys.exit(getattr(os, 'EX_NOHOST', 1))

	async def run_consumer(self):
		"""Polls the multiprocessing queue for received packets."""
		loop = asyncio.get_running_loop()
		self._consumer_proc = multiprocessing.Process(
			target=aprs_consumer_worker,
			args=(
				self.cfg.from_call,
				self.cfg.aprs_passcode,
				self.cfg.aprsis_servers,
				self.cfg.aprsis_port,
				self.cfg.aprsis_filter,
				self._queue,
				self._out_queue,
				self._ack_queue,
			),
			daemon=True,
		)
		self._consumer_proc.start()
		logging.debug('Started APRS consumer process (PID: %d)', self._consumer_proc.pid)
		while True:
			try:
				packet = await loop.run_in_executor(None, self._queue.get)
				self.aprs_traffic(packet)
			except Exception as e:
				logging.error('Error processing queued APRS packet: %s', e)

	def aprs_traffic(self, packet: str):
		"""Callback function to process incoming APRS packets from the server."""
		if isinstance(packet, bytes):
			packet = packet.decode('ascii', errors='replace')
			if packet.split(':', 1)[-1][:1] in '#$%)*,<?T[_{}':
				return
			try:
				parsed_packet = aprslib.parse(packet)
				packet_format = parsed_packet.get('format', '')
				if packet_format and isinstance(packet_format, str) and 'message' in packet_format and not parsed_packet.get('response'):
					from_call = parsed_packet.get('from', 'UNKNOWN')
					addresse = parsed_packet.get('addresse', 'UNKNOWN')
					message_text = parsed_packet.get('message_text', '')
					msg_no = parsed_packet.get('msgNo')
					path = parsed_packet.get('path', [])
					logging.getLogger('aprs.traffic').info('Received APRS message from %s: [%s]', from_call, packet)
					if addresse == self.cfg.from_call and msg_no:
						if self.cfg.from_call in path:
							logging.getLogger('aprs.traffic').debug('Skipping ACK for message %s from %s: sender already in path', msg_no, from_call)
							return

						async def respond():
							ack_payload = f'{self.cfg.from_call}>{self.cfg.to_call}::{from_call:9s}:ack{msg_no}'
							logging.getLogger('aprs.traffic').debug('Replying ACK for message %s from %s', msg_no, from_call)
							if await self.send_packet(ack_payload, 'ack'):
								msg_head = 'Message'
								if message_text.startswith('?'):
									query = message_text.upper().strip()
									msg_head = 'Query'
									if query == '?APRS?':
										reply = f'{self.cfg.from_call}>{self.cfg.to_call}::{from_call:9s}:Queries: ?APRSP ?APRSS ?APRST/?PING ?APRSV/?ABOUT/?VER/?CPU'
										await self.send_packet(reply, 'query-reply')
									elif query == '?APRSP':
										await self.send_position()
									elif query == '?APRSS':
										await self.send_status()
									elif query in ('?APRST', '?PING?'):
										reply = f'{self.cfg.from_call}>{self.cfg.to_call}::{from_call:9s}:Trace: APRS-IS'
										await self.send_packet(reply, 'query-reply')
										await self.send_header()
										await self.send_telemetry()
									elif query in ('?APRSV', '?ABOUT', '?VER', '?CPU'):
										cpu_load = f'{self.sys_stats.avg_cpu / 10:.1f}%'
										reply = f'{self.cfg.from_call}>{self.cfg.to_call}::{from_call:9s}:{self.cfg.app_name}, {self.sys_stats.os_info}, CPU: {cpu_load}'
										await self.send_packet(reply, 'query-reply')
									else:
										reply = f'{self.cfg.from_call}>{self.cfg.to_call}::{from_call:9s}:Unknown query. Try ?APRS?'
										await self.send_packet(reply, 'query-reply')

								tg_msg = f'<u>APRS {msg_head} Received</u>\n\n<b>From</b>: {from_call}\n<b>Text</b>: {message_text}'
								wa_msg = f'_APRS {msg_head} Received_\n\n*From*: {from_call}\n*Text*: {message_text}'
								sg_msg = f'APRS {msg_head} Received\n\nFrom: {from_call}\nText: {message_text}'
								if msg_no:
									tg_msg += f'\n<b>ID</b>: {msg_no}'
									wa_msg += f'\n*ID*: {msg_no}'
									sg_msg += f'\nID: {msg_no}'
								await self.tg_logger.log(tg_msg, tid=self.cfg.telegram_msg_tid)
								await self.wa_logger.log(wa_msg)
								await self.sg_logger.log(sg_msg)

						asyncio.create_task(respond())
				else:
					logging.getLogger('aprs.traffic').debug(
						'Ignoring APRS %s packet from %s: [%s]', parsed_packet.get('format', 'unknown'), parsed_packet.get('from', 'UNKNOWN'), packet
					)
			except APRSParseError as e:
				logging.getLogger('aprs.traffic').warning('Failed to parse incoming APRS packet: %s [%s]', e, packet)
			except (TypeError, ValueError, KeyError) as e:
				logging.getLogger('aprs.traffic').error('Data error in APRS callback: %s [%s]', e, packet)
			except Exception as e:
				logging.getLogger('aprs.traffic').error('Unexpected error in APRS callback: %s [%s]', e, packet)

	async def send_packet(self, payload, log_context='packet', max_retries=3):
		"""Send a packet and wait for acknowledgment from the worker."""
		msg_id = random.getrandbits(32)
		try:
			self._out_queue.put((msg_id, payload))
			loop = asyncio.get_running_loop()
			start_time = time.monotonic()
			while time.monotonic() - start_time < 10:
				try:
					ack_id, success = await loop.run_in_executor(None, self._ack_queue.get, True, 0.1)
					if ack_id == msg_id:
						return success
					else:
						self._ack_queue.put((ack_id, success))
						await asyncio.sleep(0.1)
				except Exception:
					await asyncio.sleep(0.1)
					continue
			logging.error('Timeout waiting for ACK for %s', log_context)
			return False
		except Exception as e:
			logging.error('Failed to queue %s: %s', log_context, e)
			return False

	async def send_position(self, gps_data=None, is_moving=False, symbt=None, symb=None):
		"""Send APRS position packet to APRS-IS."""
		import humanize

		loc_data, _ = gps_data if gps_data else await self.gps_handler.get_loc_and_sat()
		cur_time, cur_lat, cur_lon, cur_alt, cur_spd, cur_cse = loc_data
		latstr = APRSConverter.lat_to_aprs(cur_lat)
		lonstr = APRSConverter.lon_to_aprs(cur_lon)
		altstr = APRSConverter.alt_to_aprs(cur_alt)
		csestr = APRSConverter.cse_to_aprs(cur_cse)
		spdknt = APRSConverter.spd_to_knot(cur_spd)
		spdkmh = APRSConverter.spd_to_kmh(cur_spd)
		mmdvminfo = self.sys_stats.mmdvm_info
		mmdvmphg = self.sys_stats.mmdvm_phg
		comment = '; '.join(filter(None, [mmdvminfo]))
		timestamp, iso_timestamp = self._get_timestamps(cur_time)
		symbt = symbt or self.cfg.symbol_table
		symb = symb or self.cfg.symbol
		if self.cfg.symbol_overlay and symb not in ['(', '>']:
			symbt = self.cfg.symbol_overlay
		extstr = ''
		ext_tg = ''
		ext_wa = ''
		if not is_moving:
			extstr = mmdvmphg
			if mmdvmphg.startswith('PHG') and len(mmdvmphg) == 7:
				p = int(mmdvmphg[3])
				h = ord(mmdvmphg[4]) - 48
				g = int(mmdvmphg[5])
				d = int(mmdvmphg[6])
				p_w, h_ft, dir_deg = p * p, 10 * (2**h), d * 45
				dir_txt = ['Omni', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW', 'N'][d]
				dir_deg = f' ({dir_deg}°)' if d > 0 else ''
				ext_tg = (
					f'\n\t{mmdvmphg}'
					f'\n\t\t<b>Power</b>: {humanize.metric(int(p_w), "W", precision=1)}'
					f'\n\t\t<b>Height</b>: {humanize.metric(int(h_ft), "ft", precision=1)}'
					f'\n\t\t<b>Gain</b>: {humanize.metric(int(g), "dB", precision=1)}'
					f'\n\t\t<b>Direction</b>: {dir_txt}{dir_deg}'
				)
				ext_wa = (
					f'\n\t{mmdvmphg}'
					f'\n\t\t*Power*: {humanize.metric(int(p_w), "W", precision=1)}'
					f'\n\t\t*Height*: {humanize.metric(int(h_ft), "ft", precision=1)}'
					f'\n\t\t*Gain*: {humanize.metric(int(g), "dB", precision=1)}'
					f'\n\t\t*Direction*: {dir_txt}{dir_deg}'
				)
				ext_sg = (
					f'\n\t{mmdvmphg}'
					f'\n\t\tPower: {humanize.metric(int(p_w), "W", precision=1)}'
					f'\n\t\tHeight: {humanize.metric(int(h_ft), "ft", precision=1)}'
					f'\n\t\tGain: {humanize.metric(int(g), "dB", precision=1)}'
					f'\n\t\tDirection: {dir_txt}{dir_deg}'
				)
		else:
			extstr = f'{csestr}/{spdknt}'
			ext_tg = (
				f'\n\t<b>Heading</b>: {int(cur_cse)}°'
				f'\n\t<b>Speed</b>: {humanize.metric(float(spdkmh), "km/h", precision=1)} | {humanize.metric(float(spdknt), "kn", precision=1)} | {humanize.metric(cur_spd, "m/s")}'
			)
			ext_wa = (
				f'\n\t*Heading*: {int(cur_cse)}°'
				f'\n\t*Speed*: {humanize.metric(float(spdkmh), "km/h", precision=1)} | {humanize.metric(float(spdknt), "kn", precision=1)} | {humanize.metric(cur_spd, "m/s")}'
			)
			ext_sg = (
				f'\n\tHeading: {int(cur_cse)}°'
				f'\n\tSpeed: {humanize.metric(float(spdkmh), "km/h", precision=1)} | {humanize.metric(float(spdknt), "kn", precision=1)} | {humanize.metric(cur_spd, "m/s")}'
			)
		lookup_table = symbt if symbt in ['/', '\\'] else '\\'
		sym_desc = symbols.get_desc(lookup_table, symb)
		payload = f'{self.cfg.from_call}>{self.cfg.to_call}:/{timestamp}{latstr}{symbt}{lonstr}{symb}{extstr}{altstr}{comment}'
		tg_pos = (
			f'<u>{self.cfg.from_call} Position</u>\n\n'
			f'<b>Time</b>: {iso_timestamp}\n'
			f'<b>Symbol</b>: {symbt}{symb} ({sym_desc})\n'
			f'<b>Position</b>:\n'
			f'\t<b>Latitude</b>: {cur_lat}\n'
			f'\t<b>Longitude</b>: {cur_lon}\n'
			f'\t<b>Altitude</b>: {cur_alt}m{ext_tg}\n'
			f'<b>Comment</b>: {comment}'
		)
		wa_pos = (
			f'_{self.cfg.from_call} Position_\n\n'
			f'*Time*: {iso_timestamp}\n'
			f'*Symbol*: {symbt}{symb} _({sym_desc})_\n'
			f'*Position*:\n'
			f'\t*Latitude*: {cur_lat}\n'
			f'\t*Longitude*: {cur_lon}\n'
			f'\t*Altitude*: {cur_alt}m{ext_wa}\n'
			f'*Comment*: {comment}'
		)
		sg_pos = (
			f'{self.cfg.from_call} Position\n\n'
			f'Time: {iso_timestamp}\n'
			f'Symbol: {symbt}{symb} ({sym_desc})\n'
			f'Position:\n'
			f'\tLatitude: {cur_lat}\n'
			f'\tLongitude: {cur_lon}\n'
			f'\tAltitude: {cur_alt}m{ext_sg}\n'
			f'Comment: {comment}'
		)
		if await self.send_packet(payload, 'position'):
			await self.tg_logger.log(tg_pos, cur_lat, cur_lon, cur_cse)
			await self.wa_logger.log(wa_pos)
			await self.sg_logger.log(sg_pos)
			return True
		return False

	async def send_header(self):
		"""Send APRS header information to APRS-IS."""
		caller = f'{self.cfg.from_call}>{self.cfg.to_call}::{self.cfg.from_call:9s}:'
		params = ['Temp', 'Load', 'RAM', 'ROM']
		units = ['deg.C', '%', 'MB', 'GB']
		eqns = ['0,0.1,0', '0,0.1,0', '0,1,0', '0,0.1,0']
		if self.cfg.gpsd_enabled:
			params.append('GPS')
			units.append('sats')
			eqns.append('0,1,0')
		payload = f'{caller}PARM.{",".join(params)}\r\n{caller}UNIT.{",".join(units)}\r\n{caller}EQNS.{",".join(eqns)}'
		tg_hdr = (
			f'<u>{self.cfg.from_call} Header</u>\n\n'
			f'<b>Parameters</b>: {",".join(params)}\n'
			f'<b>Units</b>: {",".join(units)}\n'
			f'<b>Equations</b>: {",".join(eqns)}\n\n'
			f'<b>Value</b>: <code>[a,b,c]=(a×v²)+(b×v)+c</code>'
		)
		wa_hdr = (
			f'_{self.cfg.from_call} Header_\n\n'
			f'*Parameters*: {",".join(params)}\n'
			f'*Units*: {",".join(units)}\n'
			f'*Equations*: {",".join(eqns)}\n\n'
			f'*Value*: `[a,b,c]=(a×v²)+(b×v)+c`'
		)
		sg_hdr = (
			f'{self.cfg.from_call} Header\n\n'
			f'Parameters: {",".join(params)}\n'
			f'Units: {",".join(units)}\n'
			f'Equations: {",".join(eqns)}\n\n'
			f'Value: [a,b,c]=(a×v²)+(b×v)+c'
		)
		if await self.send_packet(payload, 'header'):
			await self.tg_logger.log(tg_hdr)
			await self.wa_logger.log(wa_hdr)
			await self.sg_logger.log(sg_hdr)
			return True
		return False

	async def send_telemetry(self, gps_data=None):
		"""Send APRS telemetry information to APRS-IS."""
		import humanize

		seq = next(self.telem_seq)
		cputemp = self.sys_stats.avg_temp
		cpuload = self.sys_stats.avg_cpu
		memused = self.sys_stats.avg_vram
		diskused = self.sys_stats.storage_used
		telemmemused = int(memused / 1.0e6)
		telemdiskused = int(diskused / 1.0e8)
		payload = f'{self.cfg.from_call}>{self.cfg.to_call}:T#{seq:03d},{cputemp:d},{cpuload:d},{telemmemused:d},{telemdiskused:d}'
		tg_tlm = (
			f'<u>{self.cfg.from_call} Telemetry</u>\n\n'
			f'<b>Sequence</b>: #{seq}\n'
			f'<b>CPU Temp</b>: {cputemp / 10:.1f} °C\n'
			f'<b>CPU Load</b>: {cpuload / 10:.1f} %\n'
			f'<b>RAM Used</b>: {humanize.naturalsize(memused, binary=True)}\n'
			f'<b>ROM Used</b>: {humanize.naturalsize(diskused, binary=True)}'
		)
		wa_tlm = (
			f'_{self.cfg.from_call} Telemetry_\n\n'
			f'*Sequence*: #{seq}\n'
			f'*CPU Temp*: {cputemp / 10:.1f} °C\n'
			f'*CPU Load*: {cpuload / 10:.1f} %\n'
			f'*RAM Used*: {humanize.naturalsize(memused, binary=True)}\n'
			f'*ROM Used*: {humanize.naturalsize(diskused, binary=True)}'
		)
		sg_tlm = (
			f'{self.cfg.from_call} Telemetry\n\n'
			f'Sequence: #{seq}\n'
			f'CPU Temp: {cputemp / 10:.1f} °C\n'
			f'CPU Load: {cpuload / 10:.1f} %\n'
			f'RAM Used: {humanize.naturalsize(memused, binary=True)}\n'
			f'ROM Used: {humanize.naturalsize(diskused, binary=True)}'
		)
		if self.cfg.gpsd_enabled:
			_, sat_data = gps_data if gps_data else await self.gps_handler.get_loc_and_sat()
			_, uSat, nSat = sat_data
			payload += f',{uSat:d}'
			if nSat > 0:
				tg_tlm += f'\n<b>GPS Lock</b>: {uSat}\n<b>GPS Avail</b>: {nSat}'
				wa_tlm += f'\n*GPS Lock*: {uSat}\n*GPS Avail*: {nSat}'
				sg_tlm += f'\nGPS Lock: {uSat}\nGPS Avail: {nSat}'
		if await self.send_packet(payload, 'telemetry'):
			await self.tg_logger.log(tg_tlm)
			await self.wa_logger.log(wa_tlm)
			await self.sg_logger.log(sg_tlm)
			return True
		return False

	async def send_beacon(self, gps_data=None):
		"""Send a general beacon message with app name, os info and system uptime."""
		loc_data, _ = gps_data if gps_data else await self.gps_handler.get_loc_and_sat()
		cur_time, _, _, _, _, _ = loc_data
		_, iso_timestamp = self._get_timestamps(cur_time)
		appname = self.cfg.app_name
		osinfo = self.sys_stats.os_info
		message = f'using {appname} on {osinfo}, {self.cfg.project_url}'
		payload = f'{self.cfg.from_call}>BEACON: {message}'
		tg_beacon = f'<u>{self.cfg.from_call} Beacon</u>\n\n<b>Time</b>: {iso_timestamp}\n<b>Text</b>: {message}'
		wa_beacon = f'_{self.cfg.from_call} Beacon_\n\n*Time*: {iso_timestamp}\n*Text*: {message}'
		sg_beacon = f'{self.cfg.from_call} Beacon\n\nTime: {iso_timestamp}\nText: {message}'
		if await self.send_packet(payload, 'beacon'):
			await self.tg_logger.log(tg_beacon)
			await self.wa_logger.log(wa_beacon)
			await self.sg_logger.log(sg_beacon)
			return True
		return False

	async def send_status(self, gps_data=None):
		"""Send APRS status information to APRS-IS."""
		loc_data, sat_data = gps_data if gps_data else await self.gps_handler.get_loc_and_sat()
		cur_time, lat, lon, _, _, _ = loc_data
		timestamp, iso_timestamp = self._get_timestamps(cur_time)
		gridsquare = f'{APRSConverter.latlon_to_grid(lat, lon)}'
		address = self.geolocation.get_address(lat, lon)
		near_add = self.geolocation.format_address(address)
		near_add_tg = self.geolocation.format_address(address, True)
		uptime = self.sys_stats.uptime
		traffic = self.sys_stats.traffic_info
		sats_info = ''
		if self.cfg.gpsd_enabled:
			_, uSat, nSat = sat_data
			if nSat > 0:
				sats_info = f'gps {uSat}/{nSat}'
		payload = f'{self.cfg.from_call}>{self.cfg.to_call}:>{timestamp}{"; ".join(filter(None, [gridsquare, near_add, uptime, traffic, sats_info]))}'
		tg_stat = (
			f'<u>{self.cfg.from_call} Status</u>\n\n'
			f'<b>Time</b>: {iso_timestamp}\n'
			f'<b>Text</b>: {"; ".join(filter(None, [gridsquare, near_add_tg, uptime, traffic, sats_info]))}'
		)
		wa_stat = (
			f'_{self.cfg.from_call} Status_\n\n'
			f'*Time*: {iso_timestamp}\n'
			f'*Text*: {"; ".join(filter(None, [gridsquare, near_add, uptime, traffic, sats_info]))}'
		)
		sg_stat = (
			f'{self.cfg.from_call} Status\n\nTime: {iso_timestamp}\nText: {"; ".join(filter(None, [gridsquare, near_add, uptime, traffic, sats_info]))}'
		)
		if os.path.exists(self.cfg.status_file):
			try:
				with open(self.cfg.status_file, 'r') as f:
					if f.read() == payload:
						return
			except OSError:
				pass
		if await self.send_packet(payload, 'status'):
			try:
				with open(self.cfg.status_file, 'w') as f:
					f.write(payload)
			except OSError:
				pass
			await self.tg_logger.log(tg_stat)
			await self.wa_logger.log(wa_stat)
			await self.sg_logger.log(sg_stat)
			return True
		return False

	def close(self):
		"""Close the APRS-IS connection and stop the consumer process."""
		if self._consumer_proc and self._consumer_proc.is_alive():
			self._consumer_proc.terminate()
		if self.ais:
			try:
				self.ais.close()
			except Exception:
				pass


def aprs_consumer_worker(call, passcode, servers, port, aprs_filter, queue, out_queue, ack_queue):
	"""Isolated worker process to handle the blocking APRS-IS consumer."""
	import contextlib
	import logging
	import threading
	import time

	import aprslib
	from aprslib.exceptions import ConnectionError, LoginError

	logging.basicConfig(level=logging.INFO, format='%(asctime)s | (Worker) %(levelname)-8s | %(name)s.%(funcName)s:%(lineno)d | %(message)s')
	c_svr_idx = 0
	ais = None
	sender_thread_started = False

	def sender_thread():
		nonlocal ais
		while True:
			try:
				msg_id, payload = out_queue.get()
				if ais and getattr(ais, '_connected', False):
					try:
						ais.sendall(payload)
						logging.info('(Worker) Sent: %s', payload.strip())
						ack_queue.put((msg_id, True))
					except Exception as e:
						logging.error('(Worker) Send failed: %s', e)
						ack_queue.put((msg_id, False))
				else:
					logging.warning('(Worker) Dropping packet, not connected: %s', payload.strip())
					ack_queue.put((msg_id, False))
			except Exception as e:
				logging.error('(Worker) Error in sender thread: %s', e)

	while True:
		c_svr = servers[c_svr_idx]
		logging.info('Consumer attempting to connect to APRS-IS server %s:%d', c_svr, port)
		ais = None
		try:
			ais = aprslib.IS(callsign=call, passwd=passcode, host=c_svr, port=port)
			ais.connect()
			if aprs_filter:
				ais.set_filter(aprs_filter)
			logging.info('Consumer connected and listening to APRS-IS server %s:%d', c_svr, port)
			if not sender_thread_started:
				threading.Thread(target=sender_thread, daemon=True).start()
				sender_thread_started = True
			ais.consumer(lambda packet: queue.put(packet), raw=True)
		except (ConnectionError, TimeoutError, EOFError) as err:
			logging.warning('Consumer connection lost to %s:%d: %s', c_svr, port, err)
		except LoginError as err:
			logging.error('Consumer login failed for %s: %s', call, err)
			time.sleep(30)
		except Exception as e:
			logging.error('Consumer unexpected error with %s:%d: %s', c_svr, port, e, exc_info=True)
		finally:
			if ais:
				with contextlib.suppress(Exception):
					ais.close()
			logging.info('Consumer connection closed.')
		c_svr_idx = (c_svr_idx + 1) % len(servers)
		logging.info('Cycling to next APRS-IS server in 10 seconds...')
		time.sleep(10)


def setup_signal_handling(reload_event):
	"""Setup signal handlers for reloading configuration."""
	loop = asyncio.get_running_loop()

	def signal_handler():
		logging.info('SIGHUP received. Reloading configuration...')
		reload_event.set()

	try:
		loop.add_signal_handler(signal.SIGHUP, signal_handler)
	except (AttributeError, NotImplementedError):
		logging.debug('Signal handling not supported on this platform.')


async def initialize_session(cfg):
	"""Initialize the APRS session components."""
	cfg.reload()
	gps_handler = GPSHandler(cfg)
	if cfg.gpsd_enabled:
		loc_data, _ = await gps_handler.get_loc_and_sat()
		_, cfg.latitude, cfg.longitude, cfg.altitude, _, _ = loc_data
	if cfg.latitude == 0 and cfg.longitude == 0:
		cfg.latitude, cfg.longitude = await GPSHandler.get_coordinates()
	tg_logger = TelegramLogger(cfg)
	wa_logger = WhatsAppLogger(cfg)
	sg_logger = SignalLogger(cfg)
	sys_stats = SystemStats(cfg)
	sys_stats.update_metrics()
	geolocation = Geolocation(cfg.app_name, cfg.project_url, cfg.geoloc_cache_file)
	telem_seq = Sequence(cfg.lib_dir, name='telem_sequence', modulo=1000)
	aprs_sender = APRSSender(cfg, tg_logger, wa_logger, sg_logger, sys_stats, gps_handler, geolocation, telem_seq)
	timer = Timer(cfg.tmp_dir)
	sb = SmartBeaconing(cfg)
	scheduled_msg_handler = ScheduledMessageHandler(cfg, gps_handler)
	return aprs_sender, timer, sb, sys_stats, scheduled_msg_handler, gps_handler


def should_send_position(cfg, timer_tick, sb, gps_data):
	"""Determine if a position update is needed."""
	return (cfg.gpsd_enabled and cfg.smartbeaconing_enabled and sb.should_send(gps_data)) or (timer_tick % 1800 == 1)


def _get_tasks(cfg, timer_tick, sb, gps_data, aprs_sender):
	class Task(NamedTuple):
		condition: bool
		func: Callable
		args: tuple
		kwargs: dict

	loc_data, _ = gps_data if gps_data else (None, None)
	now = dt.datetime.now()
	return [
		Task((now.minute == 0 and now.second == 0), aprs_sender.send_header, (), {}),
		Task(
			should_send_position(cfg, timer_tick, sb, loc_data),
			aprs_sender.send_position,
			(),
			{'gps_data': gps_data, 'is_moving': sb.is_moving, 'symbt': sb.symbt, 'symb': sb.symb},
		),
		Task(timer_tick % 900 == 1, aprs_sender.send_telemetry, (), {'gps_data': gps_data}),
		Task(timer_tick % 3600 == 1, aprs_sender.send_beacon, (), {'gps_data': gps_data}),
	]


async def process_loop(cfg, aprs_sender, timer, sb, sys_stats, reload_event, scheduled_msg_handler, gps_handler, gps_data):
	"""Run the main processing loop."""
	if cfg.mice_enabled:
		watcher = mic_e.MMDVMLogWatcher(cfg.mmdvmhost_file)

		async def watch_mmdvm():
			async for event in watcher.watch():
				if event[0] == 'start':
					_, callsign, source, msg_bits = event
					logging.info('MMDVM TX Start: %s (%s) - Status: %s', callsign, source, msg_bits)
					watcher.set_is_moving(sb.is_moving)
				elif event[0] == 'end':
					_, callsign, duration, msg_bits = event
					logging.info('MMDVM TX End: %s (%.2fs) - Status: %s', callsign, duration, msg_bits)
					loc, _ = await gps_handler.get_loc_and_sat()
					dest, info = mic_e.MicEEncoder.encode(
						loc.lat, loc.lon, course=loc.cse, speed=loc.spd / 0.51444, status_bits=msg_bits, symbol=cfg.symbol, table=cfg.symbol_table
					)
					payload = f'{cfg.from_call}>MIC:`{dest}{info}MMDVM:{callsign}'
					await aprs_sender.send_packet(payload, 'mic-e')

		asyncio.create_task(watch_mmdvm())
	while True:
		timer_tick = next(timer)
		if reload_event.is_set():
			break
		if timer_tick % 20 == 0:
			sys_stats.update_metrics()
		packet_sent_this_cycle = False
		position_packet_triggered = False
		tasks_to_run = _get_tasks(cfg, timer_tick, sb, gps_data, aprs_sender)
		for task in tasks_to_run:
			if task.condition:
				try:
					res = await task.func(*task.args, **task.kwargs)
					sent = res if isinstance(res, bool) else True
					if sent:
						packet_sent_this_cycle = True
					if task.func == aprs_sender.send_position:
						position_packet_triggered = True
				except Exception as e:
					logging.error('Error executing task %s: %s', task.func.__name__, e, exc_info=True)
		if position_packet_triggered and scheduled_msg_handler.messages:
			try:
				res = await scheduled_msg_handler.send_all(aprs_sender, gps_data=gps_data)
				if res:
					packet_sent_this_cycle = True
			except Exception as e:
				logging.error('Error executing scheduled message: %s', e, exc_info=True)
		if packet_sent_this_cycle:
			await aprs_sender.send_status(gps_data=gps_data)
		await asyncio.sleep(1)
		gps_data = await gps_handler.get_loc_and_sat()


async def main():
	"""Main function to run the APRS reporting loop."""
	reload_event = asyncio.Event()
	setup_signal_handling(reload_event)
	cfg = Config()
	health_check_task = None
	gps_polling_task = None
	aprs_consumer_task = None
	while True:
		reload_event.clear()
		aprs_sender, timer, sb, sys_stats, scheduled_msg_handler, gps_handler = await initialize_session(cfg)
		aprs_consumer_task = asyncio.create_task(aprs_sender.run_consumer())
		if cfg.gpsd_enabled:
			health_check_task = asyncio.create_task(gps_handler.run_health_check())
			gps_polling_task = asyncio.create_task(gps_handler.run_polling())
			await asyncio.sleep(2)
		gps_data = await gps_handler.get_loc_and_sat()
		async with aprs_sender:
			appName = cfg.app_name.split('/')[0]
			startText = f'🚀 {appName} Started'
			reloadText = f'🔄 {appName} Reloaded'
			stopText = f'🛑 {appName} Stopped'
			await aprs_sender.tg_logger.log(startText)
			await aprs_sender.wa_logger.log(startText)
			await aprs_sender.sg_logger.log(startText)
			try:
				await process_loop(cfg, aprs_sender, timer, sb, sys_stats, reload_event, scheduled_msg_handler, gps_handler, gps_data)
			finally:
				if reload_event.is_set():
					await aprs_sender.tg_logger.log(reloadText)
					await aprs_sender.wa_logger.log(reloadText)
					await aprs_sender.sg_logger.log(reloadText)
				else:
					await aprs_sender.tg_logger.log(stopText)
					await aprs_sender.wa_logger.log(stopText)
					await aprs_sender.sg_logger.log(stopText)
				await aprs_sender.tg_logger.stop_location()
				if health_check_task:
					health_check_task.cancel()
				if gps_polling_task:
					gps_polling_task.cancel()
				if aprs_consumer_task:
					aprs_consumer_task.cancel()
				aprs_sender.close()
		if not reload_event.is_set():
			break


if __name__ == '__main__':
	cfg = Config()
	configure_logging(cfg)
	exit_code = 0
	try:
		logging.info('Starting the application...')
		asyncio.run(main())
	except KeyboardInterrupt:
		logging.info('Stopping application...')
	except Exception as e:
		logging.critical('Critical error occurred: %s', e, exc_info=True)
		exit_code = 1
	finally:
		logging.info('Exiting script...')
		sys.exit(exit_code)
