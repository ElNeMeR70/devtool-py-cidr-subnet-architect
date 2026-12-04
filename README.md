# devtool-py-cidr-subnet-architect — VPC CIDR Splitter, IP Overlap Detector & Subnet Mask Calculator

> Calculates usable host ranges, broadcast addresses, bitmasks, splits AWS/GCP VPC CIDRs into equal subnets, and detects overlapping network blocks.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Calculates usable host ranges, broadcast addresses, bitmasks, splits AWS/GCP VPC CIDRs into equal subnets, and detects overlapping network blocks.

**AR (مهندس الشبكات السحابية VPC ومقسم النطاقات CIDR وكاشف التداخل):** يحسب نطاقات الشبكات الفرعية Subnets ويقسم شبكات VPC السحابية ويكتشف أي تداخل في عناوين IP.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-cidr-subnet-architect.git
cd devtool-py-cidr-subnet-architect
python core.py 10.20.0.0/16 --split 20
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-cidr-subnet-architect)
