"""US4208099A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.1734, 0.3517, 1.6134),  # 1
    (-5.6938, 0.9516, 1.7495),
    (-1.9263, 3.9939, None),
    (3.2426, 0.6328, 1.4925),
    (-2.1982, 0.2434, 1.80518),  # 5
    (149.0899, 0.0341, None),
    (2.6376, 0.9031, 1.4925),
    (-1.6493, 0.2872, 1.5213),
    (13.3607, 0.0243, None),
    (1.6702, 0.6167, 1.4925),  # 10
    (127.6624, 0.0243, None),
    (0.9776, 1.0304, 1.78472),
    (0.5775, 0.1638, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4208099A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
