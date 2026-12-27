"""US8305697B1/embodiment-9: miniature camera lens, 5 elements, 4.29 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.29 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.67015, 0.79, (1.544, 55.9)),
    (-15.4042, 0.045, None),
    (100.0, 0.303, (1.634, 23.8)),
    (3.0242, 0.49, None),  # 5
    (-51.9858, 0.327, (1.634, 23.8)),
    (46.0082, 0.295, None),
    (-2.79828, 0.865, (1.544, 55.9)),
    (-0.84927, 0.306, None),
    (-3.8864, 0.355, (1.544, 55.9)),  # 10
    (1.40071, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.612, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.75122, 2.02762e-01, -1.81904e-01, 1.41092e-01, -3.23979e-02, -5.21945e-02, 2.32001e-02),
    3: (1.15569, -2.12635e-02, 6.27588e-02, -2.03616e-01, 2.85137e-01, -2.69938e-01, 7.69446e-02),
    4: (90.0, -1.55691e-02, 1.58889e-02, 2.37429e-01, -6.58106e-01, 6.78827e-01, -2.84876e-01),
    5: (3.61095, -3.43223e-02, 4.43234e-02, 1.41576e-01, -3.43372e-01, 3.36794e-01, -1.167e-01),
    6: (90.0, -1.76515e-01, -1.56581e-01, 2.4963e-01, -2.15516e-01, 9.10668e-02, 0.0),
    7: (-71.6403, -1.09958e-01, -9.98126e-02, 1.20811e-01, -4.93236e-02, 1.0801e-02, 0.0),
    8: (2.97629, 1.05504e-03, 8.30786e-02, -1.74977e-01, 1.9586e-01, -9.57501e-02, 1.79023e-02),
    9: (-3.17884, -1.23063e-01, 1.13712e-01, -8.6571e-02, 4.35265e-02, -9.72237e-03, 6.82434e-04),
    10: (-44.2392, -1.67196e-02, -2.01577e-02, 8.49463e-03, -5.71669e-04, -1.18144e-04, 1.39048e-05),
    11: (-11.0237, -5.04612e-02, 1.20365e-02, -3.87579e-03, 9.478e-04, -1.32528e-04, 7.85591e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-9")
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
