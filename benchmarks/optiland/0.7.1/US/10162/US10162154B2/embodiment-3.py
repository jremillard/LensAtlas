"""US10162154B2/embodiment-3: miniature camera lens, 5 elements, 3.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.520032702, 0.495, (1.515, 56.55)),
    (9.097839162, 0.0, None),
    (INF, 0.243, None),
    (4.804975464, 0.2, (1.642, 22.46)),  # 5
    (2.791049568, 0.112, None),
    (8.540751542, 0.448, (1.545, 55.96)),
    (-11.02829187, 0.488, None),
    (-2.669341928, 0.635, (1.545, 55.96)),
    (-0.833183905, 0.1, None),  # 10
    (2.766005995, 0.5, (1.545, 55.96)),
    (0.79057641, 0.676, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.634, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-10.30628, 1.105486e-01, -3.866069e-01, 1.183991e+00, -2.298417e+00, 2.360876e+00, -1.128988e+00, 1.311908e-01, 5.170214e-05),
    3: (-89.94551, -1.006015e-01, 2.106329e-01, -1.019534e+00, 2.228731e+00, -2.879277e+00, 1.977056e+00, -5.691531e-01, 0.0),
    5: (-89.99811, -1.410183e-01, 2.059967e-01, -1.483946e+00, 3.537102e+00, -4.487889e+00, 2.93268e+00, -7.756046e-01, 0.0),
    6: (-34.55243, -6.989857e-02, 2.960986e-01, -1.074343e+00, 1.836317e+00, -1.660523e+00, 7.589501e-01, -1.394244e-01, 0.0),
    7: (-13.85066, -2.106212e-01, 6.385043e-01, -1.195188e+00, 1.449656e+00, -1.06801e+00, 4.250277e-01, -6.91646e-02, 0.0),
    8: (-90.0, -1.89046e-01, 2.8869e-01, -4.661376e-01, 5.571707e-01, -4.295156e-01, 1.844624e-01, -3.189529e-02, 0.0),
    9: (1.040852, -2.203427e-01, 3.599544e-01, -5.737446e-01, 5.964539e-01, -3.391598e-01, 1.039528e-01, -1.376878e-02, 0.0),
    10: (-1.878229, 6.848724e-03, -1.205319e-01, 1.660731e-01, -2.032051e-01, 1.556683e-01, -5.383982e-02, 6.693723e-03, 0.0),
    11: (-89.99966, 8.467377e-02, -1.16443e-01, 6.574057e-02, -2.139996e-02, 3.901403e-03, -3.665611e-04, 1.384566e-05, 0.0),
    12: (-4.85726, -1.834307e-02, -7.76352e-03, 5.59923e-03, -1.59395e-03, 2.261632e-04, -1.587562e-05, 4.330542e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162154B2/embodiment-3")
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
