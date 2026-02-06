# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Rez package for the **tsl::robin_map** C++ header-only library (v1.3.0) - a fast hash map and hash set implementation using robin hood hashing. The repository contains packaging scripts and build configuration for integrating this library into a Rez-based build environment.

## Repository Structure

```
├── package.py          # Rez package definition and environment setup
├── rezbuild.py         # Custom Rez build script for packaging
├── get_source.sh       # Script to download and extract library source
└── source/             # Contains the actual tsl::robin_map library
    └── robin-map-1.3.0/
        ├── include/tsl/    # Header-only library files
        ├── tests/          # Test suite with Boost Test framework
        └── CMakeLists.txt  # CMake build configuration
```

## Core Library Architecture

The tsl::robin_map library provides four main classes:
- **`tsl::robin_map`** / **`tsl::robin_set`**: Fast containers using power-of-two growth policy
- **`tsl::robin_pg_map`** / **`tsl::robin_pg_set`**: Prime growth policy variants for better hash distribution

Key header files in `source/robin-map-1.3.0/include/tsl/`:
- `robin_map.h` / `robin_set.h`: Main container implementations
- `robin_hash.h`: Core robin hood hash table implementation
- `robin_growth_policy.h`: Growth policy implementations

## Development Commands

### Package Management
```bash
# Download library source from GitHub
./get_source.sh

# Build and install the Rez package
rez build --install

# Test the package in Rez environment
rez env tsl_robin_map -- [command]
```

### Testing (within source directory)
```bash
cd source/robin-map-1.3.0/tests
mkdir build && cd build
cmake ..
cmake --build .
./tsl_robin_map_tests
```

### Environment Setup
The package provides:
- `TSL_ROBIN_MAP_ROOT`: Points to package root directory
- `CPLUS_INCLUDE_PATH`: Automatically includes the library headers

## Build System Integration

This is a **header-only library** that requires:
- C++11 or later compiler
- CMake 3.3+ for building tests
- Boost Test Framework (for running tests)

The library integrates with CMake via `tsl::robin_map` target:
```cmake
target_link_libraries(your_target PRIVATE tsl::robin_map)
```

## Key Implementation Notes

- Uses robin hood hashing with backward shift deletion
- Supports heterogeneous lookups with transparent comparators
- Provides serialization/deserialization capabilities
- Offers `erase_fast()` method for performance-critical erasure operations
- Iterator invalidation differs from `std::unordered_map` - any modification invalidates all iterators