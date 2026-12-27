"""US8605368B2/embodiment-2: miniature camera lens, 5 elements, 2.71 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.71 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.164, None),  # 1: stop
    (1.00604, 0.461, (1.544, 55.9)),
    (3.2076, 0.14, None),
    (-5.4324, 0.23, (1.65, 21.4)),
    (-100.0, 0.2, None),  # 5
    (25.5327, 0.23, (1.65, 21.4)),
    (-100.0, 0.126, None),
    (-2.74749, 0.445, (1.544, 55.9)),
    (-0.80668, 0.347, None),
    (-1.60316, 0.245, (1.544, 55.9)),  # 10
    (1.56625, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.8165, 4.88696e-01, -5.62283e-01, 1.69554e+00, -2.62932e+00, -3.56335e-01, -3.31404e-01),
    3: (-13.8645, -1.28972e-01, -1.7359e-01, -2.44337e+00, 1.17893e+00, -3.12162e+00, 2.22908e+00),
    4: (-1.0, -3.59258e-01, -4.94946e-01, 5.24865e-01, -4.09148e+00, 7.69165e+00, -4.23425e+00),
    5: (-1.0, -1.11831e-01, 1.34311e-01, 4.35266e-01, 4.85202e-01, 2.83455e+00, 4.43961e-01),
    6: (-1.0, -1.90817e-01, -1.0835e-01, 6.96752e-01, -1.30175e+00, 4.92118e-01, 1.50765e-01),
    7: (-1.0, -7.36458e-02, -2.38171e-01, 4.63221e-01, -3.3765e-01, 2.92354e-01, -2.17507e-01),
    8: (0.0322056, 1.00605e-01, 1.44888e-01, -8.27869e-01, 1.50885e+00, -1.0881e+00, 2.59343e-01),
    9: (-3.92231, -1.61581e-01, 4.77664e-01, -4.45904e-01, 3.02489e-01, -1.26237e-01, 1.79379e-02),
    10: (-13.2062, -1.71357e-01, -1.55167e-02, 5.63002e-02, -4.17553e-03, -2.77007e-03, -4.16677e-04),
    11: (-15.717, -1.30605e-01, 5.22063e-02, -2.51114e-02, 7.51976e-03, -1.47072e-03, 1.10518e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-2")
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
