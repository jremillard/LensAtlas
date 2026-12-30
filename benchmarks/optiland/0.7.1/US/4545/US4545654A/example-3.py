"""Telephoto lens, 8 elements, 100 mm, f/2.9. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (91.304, 4.117, 1.54072),  # 1
    (-106.482, 0.246, None),
    (-223.623, 2.435, 1.783),
    (49.623, 0.812, None),
    (59.13, 4.802, 1.497),  # 5
    (-131.704, 0.385, None),
    (45.13, 4.037, 1.497),
    (320.435, 5.127, None),
    (-382.985, 1.946, 1.8061),
    (77.324, 0.59, None),  # 10
    (86.236, 2.346, 1.72151),
    (696.091, 12.456, None),
    (21.973, 2.535, 1.54041),
    (36.6, 21.14, None),
    (18.449, 1.282, 1.58913),  # 15
    (10.554, 30.966303, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4545654A/example-3")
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
