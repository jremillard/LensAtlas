"""Zoom lens, 19 elements, 35 to 333.04 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d25, d28, d33
    1: (2.5, 40.4, 5.4, 36.7, 78.42338),
    2: (38.1, 21.4, 51.7, 9.4, 78.51174),
    3: (58.5, 0.6, 78.4, 3.7, 78.33096),
}


def rows(d5, d14, d25, d28, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (128.4, 3.3, 1.72047),  # 1
        (64.43, 11.0, 1.497),
        (-934.34, 0.1, None),
        (61.92, 8.5, 1.497),
        (320.76, d5, None),  # 5
        (75.37, 1.8, 1.883),
        (22.0, 6.2, None),
        (-97.53, 1.5, 1.883),
        (68.97, 1.8, None),
        (43.13, 4.0, 1.84666),  # 10
        (-172.88, 2.6, None),
        (-34.87, 1.5, 1.883),
        (77.99, 3.8, 1.84666),
        (-104.93, d14, None),
        (-355.96, 4.0, 1.53256),  # 15
        (-84.01, 0.1, None),
        (125.28, 4.0, 1.53256),
        (-427.41, 0.1, None),
        (70.79, 4.0, 1.49388),
        (346.6, 0.1, None),  # 20
        (41.97, 6.0, 1.51742),
        (413.1, 2.0, 1.84666),
        (40.31, 3.5, None),
        (214.65, 4.5, 1.755),
        (-106.94, d25, None),  # 25
        (-71.65, 4.0, 1.84666),
        (-32.56, 1.5, 1.883),
        (-455.82, d28, None),
        (-457.21, 6.0, 1.7725),
        (-65.4, 1.0, None),  # 30
        (98.36, 9.0, 1.49388),
        (-59.2, 2.0, 1.84666),
        (-205.61, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4896950A/example-19")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
