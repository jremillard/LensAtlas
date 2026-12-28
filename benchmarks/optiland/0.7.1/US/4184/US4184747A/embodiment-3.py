"""US4184747A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.2984, 0.2558, 1.62041),  # 1
    (4.3117, 1.0591, 1.72),
    (-2.2152, 4.445, None),
    (4.1418, 0.737, 1.4925),
    (-2.3097, 0.2345, 1.80741),  # 5
    (-18.3411, 0.0386, None),
    (2.3135, 0.8902, 1.4925),
    (-1.9565, 0.2111, 1.57501),
    (16.4591, 0.0015, None),
    (1.5183, 0.3882, 1.4925),  # 10
    (10.8395, 0.0057, None),
    (1.109, 1.1255, 1.804),
    (0.6138, 0.1787, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-3")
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
