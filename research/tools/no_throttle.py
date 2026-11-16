"""Windows only: switch off Windows 11 power throttling ("efficiency mode", EcoQoS) for running
python.exe processes of this user, e.g. the workers of a long detached sweep.

Windows may run processes without a visible window at reduced speed even when the CPU is idle. This
calls the documented SetProcessInformation(ProcessPowerThrottling) API with the EXECUTION_SPEED bit
cleared, which any process owner may do (no administrator rights). It changes only scheduling speed,
never results.

    python research/tools/no_throttle.py            # every python.exe process
    python research/tools/no_throttle.py 1234 5678  # selected PIDs
"""
import ctypes
import subprocess
import sys
from ctypes import wintypes

PROCESS_SET_INFORMATION = 0x0200
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
ProcessPowerThrottling = 4
PROCESS_POWER_THROTTLING_CURRENT_VERSION = 1
PROCESS_POWER_THROTTLING_EXECUTION_SPEED = 0x1


class PROCESS_POWER_THROTTLING_STATE(ctypes.Structure):
    _fields_ = [("Version", wintypes.ULONG), ("ControlMask", wintypes.ULONG), ("StateMask", wintypes.ULONG)]


def python_pids() -> list[int]:
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq python.exe", "/FO", "CSV", "/NH"],
                         capture_output=True, text=True).stdout
    return [int(line.split('","')[1]) for line in out.splitlines() if line.startswith('"python.exe"')]


def unthrottle(pid: int) -> bool:
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.OpenProcess.restype = wintypes.HANDLE
    h = k32.OpenProcess(PROCESS_SET_INFORMATION | PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return False
    try:
        state = PROCESS_POWER_THROTTLING_STATE(PROCESS_POWER_THROTTLING_CURRENT_VERSION,
                                               PROCESS_POWER_THROTTLING_EXECUTION_SPEED, 0)
        return bool(k32.SetProcessInformation(h, ProcessPowerThrottling, ctypes.byref(state), ctypes.sizeof(state)))
    finally:
        k32.CloseHandle(h)


if __name__ == "__main__":
    pids = [int(a) for a in sys.argv[1:]] or python_pids()
    ok = [p for p in pids if unthrottle(p)]
    print(f"power throttling switched off for {len(ok)} of {len(pids)} python processes")
