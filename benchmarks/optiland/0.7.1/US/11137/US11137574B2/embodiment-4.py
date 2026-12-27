"""US11137574B2/embodiment-4: wide-angle lens, 4 elements, 2.33 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.33 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.147, 0.318, (1.544, 56)),  # 1
    (2.199, 0.1, None),
    (INF, 0.139, None),  # 3: stop
    (-2.347, 0.2, (1.66, 20.4)),
    (-2.626, 0.299, None),  # 5
    (-3.182, 0.526, (1.544, 56)),
    (-0.815, 0.1, None),
    (2.635, 0.276, (1.607, 26.6)),
    (1.064, 0.369, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.821, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13811, 5.3226e-02, 5.9767e-01, -8.7037e-01, 1.7958e-02, 4.6638e+00, 0.0, 0.0),
    2: (-3.356, 2.7159e-01, -1.0941e+00, 7.4633e+00, -1.6055e+01, 8.4728e+00, 7.1444e+00, 0.0),
    4: (3.0062, -2.2874e-01, -1.3919e-01, -1.0153e+00, 6.2843e+00, -2.2508e+01, 0.0, 0.0),
    5: (6.7394, -1.1344e-01, 5.6693e-02, -2.277e-01, 1.968e+00, -7.4476e+00, 0.0, 0.0),
    6: (9.5125, -8.4583e-02, -6.2586e-02, 4.0153e-01, -3.7154e-02, -2.7143e-01, 1.771e-01, -1.3997e-01),
    7: (-1.0036, 1.7193e-01, -3.413e-01, 2.4412e-01, -1.7821e-01, 3.3867e-01, 2.5605e-02, 9.5024e-04),
    8: (-82.571, 7.9393e-03, -1.5692e-01, 2.0693e-01, -1.4714e-01, 5.9182e-02, -1.2077e-02, -2.4636e-04),
    9: (-9.0403, -5.772e-02, 2.7466e-02, -3.2114e-02, 2.5975e-02, -1.1824e-02, 2.7324e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137574B2/embodiment-4")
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
