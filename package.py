# -*- coding: utf-8 -*-
name = "tsl_robin_map"
version = "1.3.0"

authors = ["m83"]
description = "tsl::robin_map header-only hash map implementation"
build_command = "python {root}/rezbuild.py {install}"
def commands():
    env.TSL_ROBIN_MAP_ROOT = "{root}"
    env.CPLUS_INCLUDE_PATH.append("{root}/include")

