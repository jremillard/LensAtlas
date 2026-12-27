"""US9013812B2/example-1: wide-angle lens, 5 elements, 1.69 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.69 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.625, 0.55, (1.8042, 46.5)),  # 1
    (2.0, 1.371, None),
    (-4.201, 0.745, (1.5312, 56)),
    (74.434, 0.991, None),
    (INF, 0.0, None),  # 5: stop
    (3.198, 2.698, (1.5312, 56)),
    (-2.532, 0.507, None),
    (4.706, 2.021, (1.7725, 49.6)),
    (-2.281, 0.5, (1.9229, 20.9)),
    (28.29, 0.3, None),  # 10
    (INF, 0.5, (1.5163, 64.1)),
    (INF, 1.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.1751, 6.768e-02, -1.157e-02, 3.337e-04, 2.697e-04, 2.538e-04, -1.105e-04, 1.049e-05),
    4: (0.0, 9.8e-02, -2.548e-02, 7.4e-02, -9.734e-02, 4.625e-02, 8.352e-03, -7.932e-03),
    6: (0.0, 4.279e-03, 1.224e-02, -1.018e-02, 2.64e-03, 0.0, 0.0, 0.0),
    7: (0.0, 8.042e-03, 6.357e-03, -2.012e-03, 6.52e-04, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9013812B2/example-1")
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
