def by_master(bookings):
    result = {}
    for b in bookings:
        result.setdefault(b["master"], []).append(b["start"])
    return {master: sorted(starts) for master, starts in result.items()}


def busy_masters(bookings):
    return {b["master"] for b in bookings}


def free_masters(masters, bookings):
    return set(masters) - busy_masters(bookings)


def count_by_service(bookings):
    counts = {}
    for b in bookings:
        counts[b["service"]] = counts.get(b["service"], 0) + 1
    return counts


def price_index(services):
    return {name: price for name, price, active in services if active}


def merge_settings(defaults, overrides):
    return {**defaults, **overrides}
