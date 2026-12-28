"""US4280757A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.65. Optiland 0.7.1.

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
    (-15.02, 0.2041, 1.50378),  # 1
    (0.9407, 0.6393, 1.43389),
    (-1.0714, 0.182, 1.6425),
    (-2.2594, 2.0285, None),
    (2.7416, 0.6147, 1.43389),  # 5
    (-2.7423, 0.1721, 1.64769),
    (-4.7414, 0.0258, None),
    (1.3552, 0.4303, 1.497),
    (-9.7852, 0.0369, None),
    (0.7434, 0.6393, 1.43389),  # 10
    (-1.5381, 0.3074, 1.64769),
    (1.068, 0.11573, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4280757A/embodiment-4")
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
