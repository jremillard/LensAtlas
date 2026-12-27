"""US9036277B2/example-4: wide-angle lens, 5 elements, 2.09 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.09 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.922, 0.6, (1.535, 56.1)),  # 1
    (3.006, 1.456, None),
    (6.933, 0.6, (1.535, 56.1)),
    (1.984, 1.996, None),
    (4.432, 3.587, (1.535, 56.1)),  # 5
    (-4.718, 0.461, None),  # 6: stop
    (3.176, 1.6, (1.535, 56.1)),
    (-1.909, 0.1, None),
    (-1.835, 0.35, (1.634, 23.9)),
    (-33.082, 0.7, None),  # 10
    (INF, 0.7, (1.517, 64.1)),
    (INF, 2.411, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.293e-03, -3.312e-05),
    2: (0.0, 3.961e-03, 2.003e-04),
    3: (0.0, -4.747e-02, 4.309e-03),
    4: (0.0, -6.486e-02, 5.65e-03),
    5: (0.0, -7.403e-03, -2.905e-05),
    6: (0.0, -2.456e-02, 6.005e-03),
    7: (0.0, -3.361e-02, 1.761e-03),
    8: (0.0, 1.734e-02, 3.224e-03),
    9: (0.0, 4.374e-02, -2.928e-03),
    10: (0.0, 1.183e-02, -6.918e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036277B2/example-4")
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
