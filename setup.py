#!/usr/bin/env python

from setuptools import setup

setup(name='lrd-bt-utils',
      version='1.0',
      description='BTPA Firmware Loading Utilities',
      scripts=['btpa_utility.py', 'btpa_firmware_loader/btpa_firmware_loader.py'],
      package_dir={'': 'btpa_firmware_loader'},
      py_modules=['uwf_processor', 'ig60_bl654_uwf_processor'],
     )
