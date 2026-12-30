"""Zoom lens, 8 elements, 36 to 77.6 mm, f/4.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (26.3978, 48.0732),
    2: (13.8897, 60.2499),
    3: (2.45, 84.2554),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (44.44, 1.6, 1.79631),  # 1
        (18.116, 7.0, None),
        (-87.699, 1.5, 1.80411),
        (47.209, 1.05, None),
        (33.197, 4.2, 1.79504),  # 5
        (-339.433, d6, None),
        (28.265, 2.5, 1.62041),
        (91.597, 0.1, None),
        (29.316, 2.5, 1.6968),
        (108.3, 0.1, None),  # 10
        (21.553, 6.35, 1.4645),
        (-51.079, 1.8, 1.80384),
        (15.757, 5.4, None),
        (175.974, 2.1, 1.72),
        (-41.107, 3.0, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
