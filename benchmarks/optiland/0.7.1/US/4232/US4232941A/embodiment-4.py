"""US4232941A/embodiment-4: microscope objective, 10 elements, 1 mm, NA 0.4. Optiland 0.7.1.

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
    (1.8259, 0.0976, 1.6134),  # 1
    (0.8299, 0.2815, 1.43389),
    (-0.8986, 0.1903, 1.6134),
    (-3.253, 0.0047, None),
    (0.5407, 0.1334, 1.6393),  # 5
    (3.036, 0.0654, None),
    (0.3677, 0.1213, 1.497),
    (-3.1662, 0.172, 1.6134),
    (0.1799, 0.2347, None),
    (-0.1889, 0.1889, 1.74),  # 10
    (0.9889, 0.1168, 1.43389),
    (-0.2833, 0.0047, None),
    (0.6625, 0.0698, 1.618),
    (-0.7427, 0.0047, None),
    (0.3474, 0.27, 1.834),  # 15
    (0.4015, 0.1316, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4232941A/embodiment-4")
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
