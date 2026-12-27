"""US12775150B2/embodiment-4: wide-angle lens, 6 elements, 1.95 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.95 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.5949, 0.6, (1.729, 54.7)),  # 1
    (2.0, 1.375, None),
    (-2.6925, 0.722, (1.545, 56.1)),
    (-1.2329, 0.03, None),
    (1.626, 0.424, (1.66, 20.4)),  # 5
    (1.1208, 0.218, None),
    (INF, -0.035, None),  # 7: stop
    (2.5099, 0.839, (1.545, 56.1)),
    (-1.3961, 0.079, None),
    (-10.4773, 0.32, (1.669, 19.5)),  # 10
    (3.6337, 0.497, None),
    (INF, 0.09, None),
    (4.4128, 0.738, (1.534, 56)),
    (2.6848, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-2.58762, -6.02354e-02, 8.07719e-02, -5.66666e-02, 2.29405e-02, -5.10604e-03, 4.98524e-04, 0.0, 0.0, 0.0),
    4: (-6.3218, -4.62861e-02, 4.7413e-02, -3.8973e-02, 2.13284e-02, -6.79943e-03, 9.82873e-04, 0.0, 0.0, 0.0),
    5: (-4.39629, 1.05061e-01, 9.19416e-02, -4.71651e-01, 5.87423e-01, -4.67744e-01, 1.84147e-01, 0.0, 0.0, 0.0),
    6: (-5.19676, -1.37346e-01, 1.32673e+00, -5.78951e+00, 1.74816e+01, -3.0909e+01, 2.41506e+01, 0.0, 0.0, 0.0),
    8: (0.397268, -5.63933e-02, 9.99465e-02, 6.35819e-01, -3.84917e+00, 7.05737e+00, -4.02917e+00, 0.0, 0.0, 0.0),
    9: (-0.0864579, -3.51121e-01, 1.78302e+00, -5.95686e+00, 1.1188e+01, -1.18008e+01, 5.44081e+00, 0.0, 0.0, 0.0),
    10: (14.1523, -7.22801e-01, 2.97137e+00, -1.10395e+01, 2.69204e+01, -4.25327e+01, 3.75577e+01, -1.36428e+01, 0.0, 0.0),
    11: (-90.0, -1.51104e-01, 5.12606e-01, -9.34445e-01, 1.1284e+00, -8.87367e-01, 4.37376e-01, -1.01885e-01, 0.0, 0.0),
    13: (2.22598, -2.60051e-01, 2.24123e-01, -1.96188e-01, 1.85613e-01, -1.34025e-01, 6.42342e-02, -1.94138e-02, 3.37588e-03, -2.58184e-04),
    14: (0.231372, -2.0265e-01, 1.15132e-01, -7.11136e-02, 3.50582e-02, -1.22869e-02, 2.89702e-03, -4.30591e-04, 3.40363e-05, -8.79791e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-4")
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
