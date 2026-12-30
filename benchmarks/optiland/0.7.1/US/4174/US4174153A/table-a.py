"""Zoom lens, 16 elements, 7 to 56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.37  # no value depends on it

POSITIONS = {  # d7, d12, d14, d31
    1: (1.16, 23.915, 12.503, 13.546),
    2: (27.801, 2.959, 6.818, 13.546),
}


def rows(d7, d12, d14, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (180.615, 2.4, 1.805),  # 1
        (48.094, 5.65, 1.607),
        (242.533, 0.1, None),
        (55.8, 5.9, 1.62),
        (-1034.5, 0.1, None),  # 5
        (39.96, 3.9, 1.744),
        (81.34, d7, None),
        (126.36, 1.2, 1.691),
        (13.872, 5.15, None),
        (-33.159, 1.0, 1.62),  # 10
        (18.364, 3.1, 1.805),
        (84.0, d12, None),
        (-15.981, 1.0, 1.744),
        (-59.82, d14, None),
        (108.104, 3.383, 1.62),  # 15
        (-45.822, 0.123, None),
        (74.746, 2.706, 1.62),
        (-113.16, 1.23, None),
        (INF, 6.15, 1.517),
        (INF, 1.845, None),  # 20
        (INF, 2.214, None),
        (36.455, 3.505, 1.62),
        (-116.115, 0.123, None),
        (19.468, 3.506, 1.62),
        (42.28, 4.92, None),  # 25
        (-20.498, 2.645, 1.847),
        (20.498, 3.998, None),
        (1124.045, 4.059, 1.713),
        (-15.055, 0.123, None),
        (18.079, 2.768, 1.62),  # 30
        (69.946, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174153A/table-a")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
