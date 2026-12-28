"""US4279476A/embodiment-8: microscope objective, 6 elements, 1 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius, thickness, index
    (8.577, 0.344, 1.48749),  # 1
    (-1.641, 0.13, 1.6779),
    (-5.365, 4.371, None),
    (1.336, 0.4, 1.497),
    (-0.883, 0.12, 1.74),  # 5
    (7.46, 0.01, None),
    (1.057, 0.349, 1.726),
    (-5.506, 0.01, None),
    (0.611, 0.588, 1.804),
    (0.339, 0.09137, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4279476A/embodiment-8")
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
