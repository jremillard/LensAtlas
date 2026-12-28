"""US4174151A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (-0.981, 0.403, 1.71736),  # 1
    (-1.8588, 0.462, None),
    (5.0035, 0.1938, 1.66998),
    (3.4138, 0.3645, 1.4925),
    (-1.9185, 1.2436, None),  # 5
    (1.9863, 0.3722, 1.4925),
    (-1.2677, 0.1643, 1.78472),
    (-5.3927, 0.0193, None),
    (0.9012, 0.2862, 1.79952),
    (2.5417, 0.7632, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4174151A/embodiment-1")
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
