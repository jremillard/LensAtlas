"""US8922914B2/embodiment-3: miniature camera lens, 4 elements, 1.36 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.36 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (0.683, 0.325, (1.544, 55.9)),
    (3.097, 0.092, None),
    (-4.336, 0.19, (1.64, 23.3)),
    (4.808, 0.05, None),  # 5
    (-1.181, 0.357, (1.544, 55.9)),
    (-0.329, 0.025, None),
    (1.249, 0.2, (1.544, 55.9)),
    (0.314, 0.26, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19151, 1.7499e-01, -3.2119e+00, 5.6863e+01, -3.0998e+02, 0.0, 0.0, 0.0),
    3: (-5.1601, -4.5973e-01, -2.3537e+01, 1.8187e+02, -8.9745e+02, 0.0, 0.0, 0.0),
    4: (90.039, -1.6654e+00, -4.5013e+01, 2.2015e+02, 1.4456e+02, -2.7762e+03, 0.0, 0.0),
    5: (67.63, 1.5803e+00, -1.6946e+01, -1.6129e+01, 2.9724e+02, -5.0906e+02, 0.0, 0.0),
    6: (5.5104, 4.4097e+00, -7.7799e+00, 9.5104e+01, -1.8623e+03, 1.19e+04, -2.8341e+04, 1.5606e+04),
    7: (-2.9975, -1.0244e+00, -3.6133e+00, 8.3577e+01, -1.1739e+02, -3.4555e+02, 2.1688e+02, 9.9668e+02),
    8: (-5.7477, -3.9633e+00, 2.0411e+01, -6.6294e+01, 1.3457e+02, -1.6995e+02, 1.4221e+02, -6.9067e+01),
    9: (-5.2116, -2.0717e+00, 9.2174e+00, -2.9761e+01, 6.2884e+01, -8.3671e+01, 6.2288e+01, -1.9488e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922914B2/embodiment-3")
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
