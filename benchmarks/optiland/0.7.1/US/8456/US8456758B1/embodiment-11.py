"""US8456758B1/embodiment-11: miniature camera lens, 5 elements, 3.58 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.58 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.46014, 0.582, (1.544, 55.9)),  # 1
    (-10.6189, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (-2.76206, 0.24, (1.64, 23.3)),
    (-100.0, 0.239, None),  # 5
    (5.6713, 0.23, (1.64, 23.3)),
    (7.2401, 0.563, None),
    (-3.421, 0.597, (1.544, 55.9)),
    (-0.97396, 0.356, None),
    (-2.56681, 0.3, (1.544, 55.9)),  # 10
    (1.58362, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.13382, 2.43795e-01, -2.71304e-01, 1.71366e-01, -8.48216e-02, -1.29887e-01, 1.02524e-01, 0.0),
    2: (47.4432, -5.31192e-03, -2.24249e-02, -1.06664e-01, 2.74202e-01, -3.23107e-01, 1.5497e-01, 0.0),
    4: (-28.0562, 1.48586e-01, 2.28618e-02, 2.49573e-02, -1.49674e-01, 4.78646e-01, -2.7541e-01, 0.0),
    5: (-90.0, 2.32583e-01, -1.2682e-01, 1.36938e-01, -1.30887e-01, 3.91225e-02, -6.98336e-02, 0.0),
    6: (27.7851, -3.68376e-01, 2.35547e-01, -1.20067e+00, 1.93917e+00, -1.44147e+00, 3.3133e-12, 0.0),
    7: (19.5015, -2.63373e-01, 1.54157e-01, -6.09801e-01, 1.11132e+00, -1.00385e+00, 3.71133e-01, 1.02776e-01),
    8: (-67.3108, -2.45404e-01, 3.03534e-01, -3.18673e-01, 1.78087e-01, -3.29838e-02, -2.23275e-03, -2.88277e-05),
    9: (-4.01015, -2.01932e-01, 1.73447e-01, -1.06638e-01, 6.27711e-02, -1.95292e-02, 1.97795e-03, -2.08232e-05),
    10: (-1.31095, -1.10407e-01, 6.81395e-02, -1.07045e-02, -5.63625e-03, 2.9271e-03, -3.78457e-04, 0.0),
    11: (-14.3048, -9.9202e-02, 4.77363e-02, -1.80163e-02, 4.15122e-03, -5.65664e-04, 3.46995e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
