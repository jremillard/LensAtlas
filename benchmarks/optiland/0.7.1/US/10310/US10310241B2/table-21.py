"""US10310241B2/table-21: zoom lens, 18 elements, 199.85 to 399.85 mm, f/4 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d10, d20, d28, d33
    1: (199.85, 4.0, 6.2, 7.167, 2.848, 18.37, 47.517, 37.597994),
    2: (300.509, 4.78, 4.1, 29.997, 2.787, 36.866, 18.586, 64.084827),
    3: (399.85, 5.85, 3.1, 36.596, 3.86, 43.957, 1.181, 95.264415),
}


def rows(d5, d10, d20, d28, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (81.092, 9.232, (1.51633, 64.14)),  # 1
        (554.79, 0.15, None),
        (122.914, 2.0, (1.8044, 39.58)),
        (52.621, 13.576, (1.497, 81.55)),
        (931.131, d5, None),  # 5
        (-637.805, 2.0, (1.762, 40.1)),
        (94.934, 5.356, (1.84666, 23.78)),
        (-944.748, 4.713, None),
        (-129.931, 2.0, (1.71736, 29.52)),
        (-933.933, d10, None),  # 10
        (77.506, 6.2, (1.7725, 49.6)),
        (-768.348, 5.06, None),
        (519.703, 2.2, (1.72047, 34.71)),
        (48.529, 1.482, None),
        (41.922, 5.0, (1.48749, 70.24)),  # 15
        (74.46, 7.74, None),
        (INF, 2.375, None),  # 17: stop
        (137.306, 4.82, (1.71736, 29.52)),
        (-69.45, 1.44, (1.65844, 50.88)),
        (46.122, d20, None),  # 20
        (7259.316, 3.38, (1.65412, 39.68)),
        (-120.548, 3.89, None),
        (-33.907, 4.03, (1.72342, 37.96)),
        (99.779, 2.25, None),
        (183.18, 5.88, (1.59522, 67.73)),  # 25
        (-44.994, 0.45, None),
        (95.346, 8.154, (1.48749, 70.24)),
        (-51.532, d28, None),
        (-81.811, 1.2, (1.8044, 39.58)),
        (52.281, 8.8, (1.6727, 32.1)),  # 30
        (-50.135, 1.92, None),
        (-62.128, 1.2, (1.6516, 58.55)),
        (501.405, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-21")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
