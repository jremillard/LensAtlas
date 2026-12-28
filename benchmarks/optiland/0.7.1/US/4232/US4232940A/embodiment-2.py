"""US4232940A/embodiment-2: microscope objective, 13 elements, 1 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius, thickness, index
    (-3.1153, 1.0749, 1.50378),  # 1
    (3.8859, 1.4553, 1.78472),
    (-17.8007, 5.0362, None),
    (-3.5664, 0.6039, 1.6134),
    (4.9215, 2.2343, 1.43389),  # 5
    (-3.2778, 0.0242, None),
    (204.4505, 0.6039, 1.6134),
    (3.9752, 2.5362, 1.43389),
    (-3.4432, 0.6039, 1.6134),
    (-8.2802, 0.465, None),  # 10
    (5.6027, 3.2609, 1.43389),
    (-4.3237, 0.6039, 1.74),
    (6.1582, 2.965, 1.755),
    (-7.4885, 0.0121, None),
    (3.4239, 1.5278, 1.72342),  # 15
    (6.7476, 0.0121, None),
    (1.6661, 1.7271, 1.883),
    (0.471, 0.4348, 1.51742),
    (INF, 0.18538, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4232940A/embodiment-2")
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
