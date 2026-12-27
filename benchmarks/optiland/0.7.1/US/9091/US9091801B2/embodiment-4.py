"""US9091801B2/embodiment-4: miniature camera lens, 5 elements, 3.73 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.733, 0.43, (1.544, 55.9)),  # 1
    (29.851, -0.023, None),
    (INF, 0.075, None),  # 3: stop
    (-4.449, 0.265, (1.65, 21.4)),
    (-4.538, 0.1, None),  # 5
    (1.919, 0.265, (1.65, 21.4)),
    (1.389, 0.626, None),
    (9.239, 0.473, (1.544, 55.9)),
    (10.768, 0.436, None),
    (1.676, 0.67, (1.544, 55.9)),  # 10
    (1.367, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.9017, -2.9294e-02, -5.4082e-02, -1.9839e-01, -1.0167e-01, 3.1752e-01, -7.2238e-02),
    2: (-1.0, -4.2194e-01, 1.1265e-01, 1.525e+00, -3.2149e+00, 2.0735e+00, 0.0),
    4: (10.0, -9.1726e-02, 4.8417e-01, 2.2492e-01, -1.2534e+00, 9.1811e-01, -6.4397e-06),
    5: (6.4894, 2.2789e-01, 5.0401e-02, -5.1424e-01, 2.0546e-01, 4.8716e-02, 0.0),
    6: (-1.0, -7.907e-02, -2.8845e-02, -2.9314e-01, 5.3426e-01, -4.583e-01, 0.0),
    7: (-4.377, 1.188e-02, 3.699e-02, -1.0312e-01, 2.5821e-02, 1.7964e-01, -1.3175e-01),
    8: (-1.0, -4.6578e-02, -5.9068e-03, -2.9456e-02, 5.6902e-02, -4.8857e-02, 1.3936e-02),
    9: (10.0, -1.6222e-01, 1.0193e-01, -4.6542e-02, 1.1395e-02, 2.7572e-04, -6.3425e-04),
    10: (-1.0, -2.6675e-01, 2.5325e-02, 1.8499e-02, -3.8829e-03, -1.2181e-04, 4.7246e-05),
    11: (-1.0, -2.1287e-01, 6.2549e-02, -1.7148e-02, 3.3719e-03, -4.0621e-04, 2.1868e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-4")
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
