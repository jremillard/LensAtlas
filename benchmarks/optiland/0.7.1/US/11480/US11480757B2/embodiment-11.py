"""US11480757B2/embodiment-11: telephoto lens, 3 elements, 28.21 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.21 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.264, 0.914, (1.544, 56)),  # 1
    (10.084, 0.309, None),
    (5.979, 1.454, (1.66, 20.4)),
    (4.051, 1.11, None),
    (17.61, 1.1, (1.804, 46.6)),  # 5
    (-131.344, -0.042, None),
    (INF, 5.042, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.838, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.97051, -1.9165e-04, -1.7569e-05, 3.3337e-06, -1.3219e-08, -4.2735e-08, 3.2954e-09, -7.5405e-11),
    2: (0.0, -1.9884e-03, 5.1766e-04, -8.2833e-05, 8.1467e-06, -5.0992e-07, 1.8528e-08, -2.9476e-10),
    3: (0.0, -2.576e-03, 5.8983e-04, -1.0164e-04, 1.0095e-05, -5.9833e-07, 1.9829e-08, -2.8554e-10),
    4: (0.0, -2.7321e-03, 2.2602e-04, -6.9616e-05, 9.3202e-06, -8.0583e-07, 3.954e-08, -9.1013e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-11")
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
