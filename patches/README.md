# Patches for the polars z/OS port

- `wheel_builder.py` — assembles the wheel from the pre-built .so.
- `smoke_test.py` — check-phase smoke test.

## Binary build pipeline (LoP + z/OS)

See CROSS_COMPILE_SKILL.md in the skills directory for the full
methodology. Key z/OS-specific components:

- Crate overlays: libc-zos, getrandom-zos, memmap2-zos, tempfile-zos,
  sysinfo-zos, psm-zos, constant_time-zos, aws-lc-rs-zos pure-Rust
  AES-GCM, fs4-zos (fcntl locking), lock_api-zos
- The `inventory` crate ctor bridge (zinv_master.c): z/OS has no
  .init_array for Rust objects; clang __attribute__((constructor))
  DOES work — the bridge calls all 320 Rust __ctor functions from a
  C constructor at DLL load time.
