"""US12775150B2/embodiment-10: wide-angle lens, 6 elements, 1.85 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.85 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (-102.9227, 0.55, (1.545, 56)),  # 1
    (2.2311, 1.272, None),
    (-2.3896, 0.988, (1.544, 56)),
    (-1.1499, 0.03, None),
    (1.4552, 0.331, (1.584, 28.2)),  # 5
    (0.9418, 0.223, None),
    (INF, -0.095, None),  # 7: stop
    (1.6793, 0.755, (1.544, 56)),
    (-2.4674, 0.03, None),
    (3.8284, 0.28, (1.669, 19.5)),  # 10
    (2.0778, 0.344, None),
    (INF, 0.531, None),
    (-3.3745, 0.431, (1.65, 21.8)),
    (-11.0675, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, 7.71253e-03, -1.61504e-03, 4.83841e-04, -8.42878e-05, 7.23565e-06, -2.37931e-07, 0.0, 0.0, 0.0),
    2: (0.000173737, 1.55747e-02, -1.61233e-02, 4.09323e-02, -3.78665e-02, 1.83159e-02, -3.34169e-03, 0.0, 0.0, 0.0),
    3: (-1.12961, -8.23176e-02, 8.04452e-02, -4.90603e-02, 1.83334e-02, -2.09626e-03, -2.18655e-04, 0.0, 0.0, 0.0),
    4: (-6.74808, -4.79398e-02, 5.66127e-02, -1.01286e-01, 1.59023e-01, -1.20127e-01, 3.67939e-02, 0.0, 0.0, 0.0),
    5: (-4.74684, 1.00328e-01, 3.97847e-01, -1.72671e+00, 2.84889e+00, -2.67565e+00, 9.96591e-01, 0.0, 0.0, 0.0),
    6: (-0.695148, -7.77955e-01, 1.94438e+00, 2.15718e+00, -5.17754e+01, 2.29327e+02, -5.13977e+02, 5.9392e+02, -2.78045e+02, 0.0),
    8: (1.70924, -2.86422e-02, 2.93031e-03, 1.69559e+00, -8.43662e+00, 1.55215e+01, -1.02114e+01, 0.0, 0.0, 0.0),
    9: (3.06861, -1.15745e+00, 7.0971e+00, -2.51855e+01, 5.20312e+01, -5.84936e+01, 2.79396e+01, 0.0, 0.0, 0.0),
    10: (-82.1707, -1.21456e+00, 6.0037e+00, -2.23679e+01, 4.85554e+01, -6.08438e+01, 3.4927e+01, -3.63509e+00, 0.0, 0.0),
    11: (-11.486, -1.36898e-01, 3.33259e-01, -4.74157e-02, -1.60027e+00, 3.88586e+00, -3.86721e+00, 1.45005e+00, 0.0, 0.0),
    13: (-32.5437, -2.03113e-01, -2.68731e-02, 1.84197e-01, -1.14693e-01, -1.34672e-01, 3.16411e-01, -2.40354e-01, 8.21357e-02, -1.06604e-02),
    14: (-67.6579, -4.92105e-02, -1.61103e-01, 2.67346e-01, -2.54676e-01, 1.56744e-01, -6.22197e-02, 1.59437e-02, -2.50405e-03, 1.86531e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-10")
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
