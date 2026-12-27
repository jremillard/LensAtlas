"""US9411134B1/embodiment-3: miniature camera lens, 5 elements, 2.74 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.74 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.201, 0.24, (1.633, 23.4)),
    (1.084, 0.122, None),
    (2.837, 0.436, (1.542, 62.9)),
    (-1.435, 0.03, None),  # 5
    (-70.65, 0.24, (1.633, 23.4)),
    (5.226, 0.449, None),
    (-1.081, 0.46, (1.633, 23.4)),
    (-1.356, 0.03, None),
    (1.897, 0.759, (1.555, 46.7)),  # 10
    (1.577, 0.6, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.3604, 2.4356e-02, -4.1532e-01, 1.3766e-01, 2.0338e-01, -2.0658e+00, 1.7174e-08, -8.3517e-10),
    3: (-4.9454, 1.9284e-01, -1.0986e+00, 1.5465e+00, -2.5663e+00, -6.5288e-02, 0.0, 0.0),
    4: (-8.2264, -7.4233e-02, -1.1439e-01, -7.4939e-02, 3.3915e-01, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-6.1431, -3.7223e-01, 1.0835e+00, -8.2111e+00, 4.0244e+01, -1.0807e+02, 1.5041e+02, -8.0907e+01),
    6: (-1.0, -3.4306e-01, 8.1156e-01, -5.4264e+00, 1.7293e+01, -2.8855e+01, 1.6094e+01, 4.4967e+00),
    7: (-7.0093, -3.2977e-01, -9.3065e-03, -5.1237e-01, 1.0625e+00, -1.2087e+00, 4.3927e-01, 7.2412e-01),
    8: (-4.135, -7.1552e-02, -9.2164e-01, 3.7873e+00, -7.5729e+00, 9.8051e+00, -6.9927e+00, 1.9924e+00),
    9: (-2.1185, -7.6368e-02, -1.6927e-01, 4.1038e-01, 5.9615e-01, -1.1965e+00, 6.4074e-01, -1.132e-01),
    10: (-13.129, -1.4564e-01, -1.7601e-01, 3.6375e-01, -1.7832e-01, -3.8784e-02, 5.8551e-02, -1.3903e-02),
    11: (-1.4879, -1.5471e-01, -3.5968e-03, 4.2901e-02, -2.3471e-02, 5.3174e-03, -4.5571e-04, -4.1745e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411134B1/embodiment-3")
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
