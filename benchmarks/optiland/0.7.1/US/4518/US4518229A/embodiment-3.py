"""Telephoto lens, 9 elements, 346.57 to 390 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d16
    1: (12.0, 19.0, 134.8511),
    2: (24.744, 6.256, 134.8519),
}


def rows(d8, d13, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (199.636, 18.0, 1.4952),  # 1
        (-181.665, 8.373, None),
        (-164.923, 3.0, 1.74),
        (-531.909, 0.884, None),
        (180.628, 12.0, 1.4952),  # 5
        (1824.417, 89.975, None),
        (-82.698, 3.507, 1.62041),
        (-82.717, d8, None),
        (1030.014, 6.712, 1.71736),
        (-69.228, 1.568, 1.61762),  # 10
        (281.867, 4.858, None),
        (-496.327, 1.971, 1.6779),
        (78.661, d13, None),
        (216.109, 2.004, 1.66446),
        (57.186, 5.5, 1.58913),  # 15
        (-184.928, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-3")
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
