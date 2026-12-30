"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.2985, 0.1861, 1.72),  # 1
    (6.1755, 0.006, None),
    (1.2449, 0.0698, 1.72),
    (0.5505, 0.2117, None),
    (2.718, 0.0698, 1.757),  # 5
    (0.6417, 0.0921, None),
    (3.1449, 0.5624, 1.61659),
    (-6.8093, 0.0047, None),
    (1.1094, 0.0698, 1.67),
    (0.6664, 0.3582, 1.5927),  # 10
    (-2.2077, 0.0791, None),
    (-19.9488, 0.2256, 1.762),
    (-0.8204, 0.0698, 1.80518),
    (1.5855, 0.1037, None),
    (-4.4064, 0.1303, 1.618),  # 15
    (-0.9207, 0.007, None),
    (7.4043, 0.1396, 1.6968),
    (-1.8352, 1.744904, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976365A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
