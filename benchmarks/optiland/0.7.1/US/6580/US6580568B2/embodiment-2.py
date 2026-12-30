"""Telephoto lens, 7 elements, 292.49 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (104.239, 7.848, 1.48749),  # 1
    (-261.923, 0.5, None),
    (70.888, 8.019, 1.497),
    (-2988.251, 1.422, None),
    (-337.621, 3.2, 1.66998),  # 5
    (92.178, 26.855, None),
    (3217.733, 2.8, 1.65412),
    (58.862, 8.611, None),
    (70.27, 4.039, 1.80518),
    (131.369, 28.265, None),  # 10
    (5471.285, 4.463, 1.61772),
    (-83.875, 13.466, None),
    (INF, 24.419, None),
    (-60.849, 2.5, 1.79952),
    (-152.822, 117.593718, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580568B2/embodiment-2")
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
