"""US4227773A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.32

ROWS = [  # radius, thickness, index
    (0.4933, 0.0853, 1.4925),  # 1
    (4.869, 0.0044, None),
    (0.314, 0.0721, 1.63854),
    (1.3149, 0.1579, 1.43389),
    (20.3323, 0.0223, 1.72825),  # 5
    (0.1602, 0.144, None),
    (-0.1584, 0.0235, 1.53256),
    (3.7731, 0.1278, 1.65844),
    (-0.2743, 0.0044, None),
    (1.1061, 0.0814, 1.4925),  # 10
    (-0.4823, 0.7141, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4227773A/embodiment-1")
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
