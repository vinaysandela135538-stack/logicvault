"""Player class for LogicVault."""

PENALTY_SECONDS = 10


class Player:
    def __init__(self, name):
        self.name = name
        self.penalties = 0        # total penalty seconds
        self.escape_time = 0      # time taken + penalties

    def add_penalty(self):
        self.penalties += PENALTY_SECONDS

    def finish(self, time_taken):
        """Set escape time = time taken + penalties."""
        self.escape_time = time_taken + self.penalties
        return self.escape_time
