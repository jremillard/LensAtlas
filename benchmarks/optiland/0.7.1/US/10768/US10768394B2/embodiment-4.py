"""US10768394B2/embodiment-4: miniature camera lens, 4 elements, 1.74 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.74 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.776, 0.12, (1.536, 56.1)),  # 1
    (-0.87, -0.007, None),
    (INF, 0.294, None),  # 3: stop
    (10.85, 0.501, (1.535, 56)),
    (35.155, 0.381, None),  # 5
    (1.735, 0.949, (1.535, 56)),
    (-0.876, 0.549, None),
    (-0.398, 0.704, (1.641, 19.5)),
    (-0.541, 0.2, None),
    (INF, 0.145, (1.508, 64.2)),  # 10
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.435, 1.768e-01, 2.2325e-01, 1.1147e+00, -7.7108e+00, 0.0, 0.0, 0.0),
    2: (1.9065, 6.3051e-01, 2.042e+00, -5.6833e-01, 1.7468e+01, 0.0, 0.0, 0.0),
    4: (-99.0, -7.9687e-01, 8.4971e-01, -6.3142e+00, 1.4203e+01, -1.5388e+01, 0.0, 0.0),
    5: (99.0, -8.9991e-01, 3.2153e-01, -4.1934e-01, 6.2073e-01, -2.9717e+00, 3.0037e+00, 0.0),
    6: (-3.5813, -2.4479e-01, -3.9865e-01, 9.3729e-01, -2.7521e+00, 3.4968e+00, -1.3853e+00, 0.0),
    7: (-0.87001, 3.3148e-01, -6.6283e-01, 6.0103e-01, -4.3042e-01, 2.1949e-01, -3.3253e-02, 0.0),
    8: (-2.0199, 4.0613e-03, -3.9208e-01, 8.3666e-01, -6.4258e-01, 2.2323e-01, -2.9004e-02, 0.0),
    9: (-2.1072, 1.1601e-01, -3.4945e-01, 4.2894e-01, -2.9948e-01, 1.217e-01, -2.6193e-02, 2.2607e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
