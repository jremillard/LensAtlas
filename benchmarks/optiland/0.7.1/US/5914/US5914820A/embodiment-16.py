"""Zoom lens, 12 elements, 82.5 to 55 mm, f/3.02 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d25
    1: (3.0, 27.634, 8.738604),
    2: (18.869, 11.64, 8.738696),
    3: (32.472, 2.5, 8.738691),
}


def rows(d6, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (154.353, 4.0, 1.618),  # 1
        (40.773, 10.392, None),
        (42.203, 7.0, 1.70055),
        (58.991, 7.517, None),
        (839.835, 3.0, 1.618),  # 5
        (141.92, d6, None),
        (68.935, 5.0, 1.618),
        (-1402.564, 0.5, None),
        (82.107, 3.0, 1.80518),
        (40.768, 2.0, None),  # 10
        (50.572, 7.0, 1.618),
        (-172.006, d12, None),
        (31.907, 8.0, 1.84666),
        (30.613, 14.0, None),
        (-94.551, 4.0, 1.6815),  # 15
        (47.744, 10.0, None),
        (1274.275, 4.0, 1.80518),
        (107.683, 12.0, 1.6968),
        (-75.076, 0.5, None),
        (82.235, 12.0, 1.618),  # 20
        (-175.539, 1.0, None),
        (624.333, 7.0, 1.618),
        (-285.428, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-16")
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
