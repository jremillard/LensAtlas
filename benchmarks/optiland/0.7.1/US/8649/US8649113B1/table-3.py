"""US8649113B1/table-3: miniature camera lens, 5 elements, 1.75 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.75 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.726, 0.212, (1.65, 21.4)),  # 1
    (1.51, 0.126, None),
    (INF, -0.064, None),  # 3: stop
    (1.18, 0.426, (1.544, 55.9)),
    (-4.304, 0.209, None),  # 5
    (-1.356, 0.22, (1.65, 21.4)),
    (-94.591, 0.055, None),
    (-2.424, 0.511, (1.544, 55.9)),
    (-0.54, 0.069, None),
    (0.906, 0.309, (1.535, 56.3)),  # 10
    (0.435, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.8643, -4.513e-02, 8.2378e-01, -4.337e+00, 1.316e+01, -1.141e+01, 0.0, 0.0),
    2: (-6.0705, 7.0237e-02, -8.6492e-01, 2.015e+01, -1.0577e+02, 2.9842e+02, 0.0, 0.0),
    4: (-4.8165, 8.162e-02, -1.2391e+00, 8.6857e+00, -7.6515e+00, 1.8784e-05, 0.0, 0.0),
    5: (-24.982, -9.9036e-01, 6.0278e-01, -1.3254e+01, 3.8796e+01, 1.8781e-05, 0.0, 0.0),
    6: (-8.5197, -2.7435e+00, 3.5328e+00, -4.4443e+01, 2.3948e+02, -3.4474e+02, 0.0, 0.0),
    7: (3.0, -1.1872e+00, 1.4593e+00, -1.1961e+00, 8.7514e-01, -1.3412e-01, 0.0, 0.0),
    8: (9.3694, 4.2389e-01, -2.9795e+00, 1.5361e+01, -5.0865e+01, 1.1337e+02, -1.4172e+02, 7.6176e+01),
    9: (-2.0529, -3.7868e-01, -1.5132e-01, 2.6632e+00, -4.9993e+00, 2.4968e+00, 1.4032e+01, -1.6051e+01),
    10: (-2.4077, -1.3379e+00, 2.6024e+00, -3.6887e+00, 3.6702e+00, -2.336e+00, 8.535e-01, -1.3629e-01),
    11: (-3.1374, -7.6768e-01, 1.4708e+00, -2.0664e+00, 1.8749e+00, -1.05e+00, 3.2543e-01, -4.2181e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-3")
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
