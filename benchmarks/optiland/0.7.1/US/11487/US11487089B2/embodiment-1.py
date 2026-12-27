"""US11487089B2/embodiment-1: miniature camera lens, 5 elements, 3.61 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.61 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.113, None),  # 1: stop
    (2.326, 0.909, (1.542, 62.9)),
    (-12.854, 0.084, None),
    (INF, -0.022, None),
    (5.024, 0.222, (1.701, 14.9)),  # 5
    (2.727, 0.295, None),
    (3.382, 0.298, (1.614, 26)),
    (3.424, 0.427, None),
    (6.129, 0.441, (1.566, 37.4)),
    (-2.763, 0.513, None),  # 10
    (3.781, 0.383, (1.544, 56)),
    (1.005, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.5802, 1.9464e-02, 3.3557e-01, -2.5056e+00, 8.789e+00, -1.7197e+01, 1.7692e+01, -7.4628e+00, 0.0, 0.0),
    3: (60.162, -3.0576e-01, 1.0606e+00, -3.1928e+00, 6.1359e+00, -6.6175e+00, 3.5621e+00, -7.208e-01, 0.0, 0.0),
    5: (7.4022, -3.4349e-01, 1.3992e+00, -3.6989e+00, 5.9511e+00, -4.9145e+00, 1.5977e+00, 0.0, 0.0, 0.0),
    6: (-12.71, -1.619e-01, 9.3551e-01, -2.3029e+00, 3.1579e+00, -2.1658e+00, 5.8602e-01, 0.0, 0.0, 0.0),
    7: (-10.75, -3.8971e-01, 4.7039e-01, 3.5867e-02, -2.7951e+00, 8.6126e+00, -1.4018e+01, 1.2692e+01, -5.7438e+00, 9.7234e-01),
    8: (-17.856, -3.3521e-01, 3.1233e-01, -8.1134e-01, 2.9346e+00, -7.1546e+00, 1.0449e+01, -8.9965e+00, 4.2319e+00, -8.2982e-01),
    9: (-7.2806, 1.3585e-01, -3.9368e-01, 7.2044e-01, -9.4139e-01, 7.8306e-01, -4.139e-01, 1.2951e-01, -2.0807e-02, 1.2415e-03),
    10: (-0.37024, 2.2864e-01, -2.1366e-01, 2.4935e-01, -2.3775e-01, 1.34e-01, -4.4345e-02, 8.625e-03, -9.2089e-04, 4.172e-05),
    11: (-3.8329, -4.4141e-01, 3.8035e-01, -2.8354e-01, 1.5837e-01, -5.7637e-02, 1.3266e-02, -1.8757e-03, 1.495e-04, -5.1624e-06),
    12: (-5.2893, -1.9315e-01, 1.5566e-01, -9.8917e-02, 4.4403e-02, -1.384e-02, 2.9045e-03, -3.8881e-04, 2.9808e-05, -9.8943e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-1")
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
