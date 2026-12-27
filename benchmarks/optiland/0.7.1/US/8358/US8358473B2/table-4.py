"""US8358473B2/table-4: miniature camera lens, 4 elements, 3.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.9 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.25263, 0.545, (1.544, 55.9)),  # 1
    (-802.4386, 0.04, None),
    (INF, 0.009, None),  # 3: stop
    (3.5812, 0.244, (1.634, 23.8)),
    (1.29149, 0.912, None),  # 5
    (-1.17849, 0.474, (1.544, 55.9)),
    (-1.18598, 0.208, None),
    (2.26239, 0.822, (1.535, 56.3)),
    (2.05288, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.11263, 1.40822e-02, 4.63013e-02, -5.44994e-02, 1.24001e-01, 0.0, 0.0),
    2: (-90.0, 1.1598e-01, -1.90874e-01, 4.08106e-01, -4.23253e-01, 0.0, 0.0),
    4: (-47.4807, 8.98965e-02, -3.59422e-01, 6.43161e-01, -8.33351e-01, 0.0, 0.0),
    5: (1.35881, -1.52792e-01, 4.4504e-02, -1.1816e-01, 1.02575e-01, -3.12074e-01, 0.0),
    6: (-4.99634, -4.18192e-01, 8.2473e-02, -1.43683e-01, 1.85547e-01, 1.19482e-01, 0.0),
    7: (-0.02, -2.05978e-01, 2.81896e-01, -3.08773e-01, 1.94282e-01, 0.0, 0.0),
    8: (-21.2128, -1.19587e-01, 7.94066e-02, -2.30659e-02, 9.42736e-04, 7.87833e-04, -1.07245e-04),
    9: (-1.38235, -1.71564e-01, 6.79844e-02, -2.39703e-02, 6.05816e-03, -1.00568e-03, 7.74255e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-4")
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
