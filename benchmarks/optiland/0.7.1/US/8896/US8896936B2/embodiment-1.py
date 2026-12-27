"""US8896936B2/embodiment-1: miniature camera lens, 5 elements, 3.48 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.48 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.169, None),  # 1: stop
    (1.484, 0.325, (1.544, 55.9)),
    (4.881, 0.045, None),
    (1.128, 0.24, (1.64, 23.3)),
    (0.78, 0.202, None),  # 5
    (3.715, 0.451, (1.544, 55.9)),
    (-2.021, 0.469, None),
    (-0.543, 0.3, (1.64, 23.3)),
    (-0.755, 0.045, None),
    (-44.843, 1.2, (1.544, 55.9)),  # 10
    (-26.47, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.504, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3895, 7.3378e-02, -5.201e-02, 1.0676e-01, 3.2431e-01, -1.6823e-01, -1.7516e-01, 0.0),
    3: (3.0, -8.3233e-02, 7.0677e-01, -5.3573e-01, 1.3366e-01, 9.7502e-02, 2.9087e-01, 0.0),
    4: (-6.1252, -1.2071e-01, 3.5715e-01, -2.7964e-01, -5.3097e-02, -1.0128e-01, -2.1514e-02, 0.0),
    5: (-2.2723, -1.4828e-01, 4.5946e-01, -5.0737e-01, 8.1618e-02, -1.0363e-01, -8.5942e-02, 0.0),
    6: (2.3914, 5.0249e-02, 2.0732e-01, 2.8825e-01, -2.3264e-01, -4.2622e-01, 4.3739e-01, -6.3428e-02),
    7: (-5.8637, -4.5442e-02, 2.3239e-01, 2.447e-01, 4.6846e-04, 3.1227e-01, -3.2321e-02, 0.0),
    8: (-1.3148, 2.5889e-01, 1.0676e-01, 2.5501e-01, -3.3582e-01, -2.0706e-02, -3.6097e-02, 4.6733e-03),
    9: (-0.87876, 2.2108e-01, 3.4022e-02, 1.5013e-01, 4.7181e-02, -8.8196e-02, -7.1102e-02, 3.8662e-02),
    10: (-1.0, -2.2825e-01, 2.9676e-02, -2.3898e-03, 2.0121e-02, 1.5141e-02, 2.6847e-03, -8.2005e-03),
    11: (-1.0, -8.113e-02, 9.6233e-03, -5.2822e-03, 2.3021e-03, -4.8306e-04, 1.1943e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896936B2/embodiment-1")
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
