"""US10095006B2/embodiment-3: camera lens, 5 elements, 18.297 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 18.297 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.978, None),  # 1: stop
    (6.554371668, 4.412, (1.565, 58)),
    (-211.7152777, 0.066, None),
    (9.98718216, 1.281, (1.565, 58)),
    (23.12125722, 0.598, None),  # 5
    (38.95570799, 0.69, (1.661, 20.4)),
    (4.810621404, 5.064, None),
    (103.702764, 2.166, (1.661, 20.4)),
    (-8.013104081, 0.264, None),
    (-5.015717295, 0.845, (1.565, 58)),  # 10
    (-21.11991266, 0.1, None),
    (INF, 0.2, (1.517, 23.89)),
    (INF, 2.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1348746, -5.776488e-05, -1.320587e-06, -1.691e-08, -1.152064e-09),
    3: (-50.0, 7.217935e-05, 2.866757e-07, 1.310354e-07, -2.40686e-09),
    4: (3.250702, -1.961148e-04, -1.201508e-05, -4.841686e-07, 3.810963e-08),
    5: (2.816764, 1.177479e-03, -9.835966e-05, 2.827975e-06, 5.896078e-08),
    6: (-21.39729, -4.370928e-04, -2.942609e-05, 3.928295e-06, -1.082415e-07),
    7: (0.6669044, -2.066273e-03, 4.108396e-05, 1.820178e-06, -2.003579e-07),
    8: (50.0, -1.510328e-03, -1.359968e-04, 5.685535e-06, -4.530401e-07),
    9: (0.0568708, -1.898175e-04, -1.393332e-04, -6.751e-07, 9.779517e-08),
    10: (-2.49489, -5.518352e-04, -6.669906e-05, -4.023061e-06, 1.984131e-07),
    11: (4.940616, -9.989111e-04, -9.25776e-07, -1.037336e-06, -3.567327e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10095006B2/embodiment-3")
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
