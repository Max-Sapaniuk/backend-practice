from bookings import (
    busy_masters,
    by_master,
    count_by_service,
    free_masters,
    merge_settings,
    price_index,
)

bookings = [
    {"master": "anna", "service": "cut", "start": 600},
    {"master": "oleh", "service": "beard", "start": 540},
    {"master": "anna", "service": "color", "start": 540},
    {"master": "anna", "service": "cut", "start": 720},
]
original = [dict(b) for b in bookings]

assert by_master(bookings) == {"anna": [540, 600, 720], "oleh": [540]}
assert by_master([]) == {}
assert busy_masters(bookings) == {"anna", "oleh"}
assert free_masters(["anna", "iryna", "oleh", "petro"], bookings) == {"iryna", "petro"}
assert count_by_service(bookings) == {"cut": 2, "beard": 1, "color": 1}
assert bookings == original, "functions must not mutate bookings"

services = [("cut", 500, True), ("beard", 300, True), ("color", 1200, False)]
assert price_index(services) == {"cut": 500, "beard": 300}

defaults = {"slot_minutes": 60, "currency": "UAH", "buffer": 0}
merged = merge_settings(defaults, {"buffer": 10})
assert merged == {"slot_minutes": 60, "currency": "UAH", "buffer": 10}
assert defaults == {"slot_minutes": 60, "currency": "UAH", "buffer": 0}, (
    "merge_settings must not mutate defaults"
)
assert merged is not defaults

print("✅ all checks passed")
