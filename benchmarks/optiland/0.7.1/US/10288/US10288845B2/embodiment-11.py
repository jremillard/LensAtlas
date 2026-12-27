"""US10288845B2/embodiment-11: camera lens, 5 elements, 12.01 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.01 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.191, 2.695, (1.545, 56)),  # 1
    (-12.183, -0.095, None),
    (INF, 0.435, None),  # 3: stop
    (-5.279, 0.705, (1.639, 23.3)),
    (5.235, 0.092, None),  # 5
    (3.395, 0.405, (1.544, 56)),
    (3.63, 0.634, None),
    (15.871, 0.35, (1.544, 56)),
    (4.064, 0.05, None),
    (3.649, 0.545, (1.66, 20.4)),  # 10
    (13.031, 0.499, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19599, -2.6802e-03, 2.5687e-03, -1.7762e-03, 6.3572e-04, -1.3185e-04, 1.4273e-05, -6.5183e-07),
    2: (17.468, 2.7225e-02, -1.985e-02, 7.7616e-03, -2.2047e-03, 3.8167e-04, -2.7327e-05, -2.1807e-07),
    4: (-30.78, 8.1656e-02, -9.4165e-02, 7.2158e-02, -3.6594e-02, 1.1255e-02, -1.846e-03, 1.2166e-04),
    5: (10.783, 2.0891e-01, -3.2159e-01, 1.82e-01, 1.0569e-01, -1.9606e-01, 9.4506e-02, -1.547e-02),
    6: (3.7985, 1.3316e-01, -2.9248e-01, 1.2596e-01, 2.1795e-01, -2.9513e-01, 1.3432e-01, -2.1632e-02),
    7: (4.8309, -2.0964e-02, 1.3009e-03, -8.968e-02, 2.2193e-01, -2.1163e-01, 9.2997e-02, -1.5774e-02),
    8: (-23.229, -2.506e-02, 1.6788e-02, -1.7816e-02, 7.7995e-03, -1.8301e-03, 1.6261e-03, -5.2514e-04),
    9: (-99.0, 1.0126e-01, -2.3031e-01, 3.8674e-01, -3.9845e-01, 2.2421e-01, -6.3451e-02, 7.0542e-03),
    10: (-12.42, -8.3408e-04, -5.4117e-02, 1.5845e-01, -1.8646e-01, 1.0641e-01, -2.9226e-02, 3.0774e-03),
    11: (12.765, -1.6554e-02, -1.591e-02, 2.9718e-02, -2.1882e-02, 7.5676e-03, -9.2294e-04, -2.8623e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-11")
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
