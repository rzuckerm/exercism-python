"""Split-second stopwatch exercise"""


class Stopwatch:
    """Implement split-second stopwatch"""

    def __init__(self, clock) -> None:
        self._clock = clock
        self.state = "stopped"
        self._start_time = None
        self.reset()

    def _elapsed(self) -> float:
        return self._tracking + (0.0 if self._start_time is None else self._clock() - self._start_time)

    @property
    def current_lap(self) -> str:
        """Get current lap"""
        return _format_time(self._elapsed())

    @property
    def previous_laps(self) -> list[str]:
        """Get list of previous laps"""
        return [_format_time(lap) for lap in self._previous_laps]

    @property
    def total(self) -> str:
        """Get total time"""
        return _format_time(self._elapsed() + sum(self._previous_laps))

    def start(self) -> None:
        """Start the stopwatch"""
        if self.state == "running":
            raise RuntimeError("cannot start an already running stopwatch")

        self._start_time = self._clock()
        self.state = "running"

    def stop(self) -> None:
        """Stop the stopwatch"""
        if self.state != "running":
            raise RuntimeError("cannot stop a stopwatch that is not running")

        self._tracking = self._elapsed()
        self._start_time = None
        self.state = "stopped"

    def lap(self) -> None:
        """Record a lap"""
        if self.state != "running":
            raise RuntimeError("cannot lap a stopwatch that is not running")

        self._previous_laps.append(self._elapsed())
        self._start_time = self._clock()

    def reset(self) -> None:
        """Reset the stopwatch"""
        if self.state != "stopped":
            raise RuntimeError("cannot reset a stopwatch that is not stopped")

        self.state = "ready"
        self._previous_laps = []
        self._tracking = 0.0


def _format_time(value: float) -> str:
    hours, minutes, seconds = int(value // 3600), int((value // 60) % 60), int(value) % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
