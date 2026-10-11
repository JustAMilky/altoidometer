# AltoidOS App (AAP) Format

## Overview

An .aap file contains an executable AltoidOS application.

## Layout

| Offset | Size | Field              |
|-------:|------|--------------------|
| 0x00   | 4    | Magic              |
| 0x04   | 2    | Format Version     |
| 0x06   | 4    | app_setup Offset   |
| 0x0A   | 4    | app_loop Offset    |
| 0x0E   | 4    | Program Size       |
| 0x12   | ...  | Code               |