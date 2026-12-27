"""US10627602B2/embodiment-5: miniature camera lens, 6 elements, 3.32 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.32 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.225, 0.413, (1.544, 55.9)),  # 1
    (8.679, 0.011, None),
    (INF, 0.039, None),  # 3: stop
    (2.994, 0.24, (1.544, 55.9)),
    (3.035, 0.319, None),  # 5
    (22.218, 0.645, (1.544, 55.9)),
    (-4.628, 0.209, None),
    (-0.973, 0.315, (1.639, 23.3)),
    (-1.19, 0.05, None),
    (11.883, 0.722, (1.544, 55.9)),  # 10
    (-5.205, 0.05, None),
    (3.356, 0.916, (1.671, 19.5)),
    (1.526, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.456, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6521, -8.2197e-03, 8.4548e-02, -2.4841e-01, 3.4131e-01, -2.613e-01, 4.9541e-02, 0.0),
    2: (-82.696, -1.3762e-01, 6.2497e-01, -1.747e+00, 2.5993e+00, -2.2792e+00, 8.5656e-01, 0.0),
    4: (-90.0, 1.7273e-01, -3.9632e-01, 9.3582e-01, -1.811e+00, 1.7057e+00, -6.3606e-01, 0.0),
    5: (-6.083, -7.8304e-02, 1.9933e-01, -3.4717e-01, 2.4951e-01, -6.1876e-02, -6.3511e-03, 0.0),
    6: (-90.0, -9.896e-02, -6.0467e-02, 1.3624e-01, -2.3275e-01, 1.0687e-01, 0.0, 0.0),
    7: (10.509, -1.379e-01, -2.549e-02, -7.3255e-02, 7.3116e-02, -1.8483e-02, 1.5074e-03, 0.0),
    8: (-2.0039, -5.0852e-02, -2.7076e-01, 1.2037e+00, -2.1088e+00, 1.8514e+00, -7.8725e-01, 1.2968e-01),
    9: (-3.0454, 7.2905e-02, -4.0765e-01, 9.009e-01, -9.2959e-01, 4.9934e-01, -1.3098e-01, 1.3107e-02),
    10: (-11.964, 1.9257e-01, -3.0275e-01, 2.5511e-01, -1.4159e-01, 4.4385e-02, -6.9142e-03, 4.1233e-04),
    11: (-1.4435, 2.2879e-01, -1.9422e-01, 9.5086e-02, -2.9043e-02, 5.0162e-03, -4.4696e-04, 1.601e-05),
    12: (-4.1485, -6.0647e-03, -1.1746e-01, 9.7398e-02, -3.7501e-02, 7.5179e-03, -7.5271e-04, 2.9479e-05),
    13: (-4.8861, -5.3817e-02, 6.0257e-03, 2.8193e-03, -1.2654e-03, 2.0597e-04, -1.5403e-05, 4.3663e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-5")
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
