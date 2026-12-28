"""US12800878B2/embodiment-1: wide-angle lens, 7 elements, 4.38 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.38 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.64, 1.0, (1.703, 52.4)),  # 1
    (12.2, 0.67, None),
    (4.86, 1.87, (1.583, 59.5)),
    (2.44, 3.13, None),
    (-5.08, 3.11, (1.595, 67.7)),  # 5
    (-7.5, 0.2, None),
    (8.2, 1.56, (1.583, 59.4)),
    (-13.98, 0.7, None),
    (INF, 1.12, None),  # 9: stop
    (11.26, 3.75, (1.603, 65.4)),  # 10
    (-3.4, 0.6, (1.785, 25.7)),
    (-12.99, 2.27, None),
    (9.44, 2.58, (1.583, 59.5)),
    (-1697.27, 0.7, None),
    (INF, 0.9, (1.56, 56)),  # 15
    (INF, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.4499, 5.138e-03, -1.389e-03, 2.223e-04, -3.24e-05, 3.183e-06, -1.933e-07, 7.002e-09, -1.39e-10, 1.165e-12),
    4: (-0.8597, 1.547e-02, -5.648e-03, 1.575e-03, -4.61e-04, 1.122e-04, -1.915e-05, 2.114e-06, -1.361e-07, 3.895e-09),
    13: (0.0, 6.276e-03, -3.28e-03, 9.788e-04, -2.079e-04, 3.009e-05, -2.816e-06, 1.613e-07, -5.13e-09, 6.926e-11),
    14: (0.0, 2.784e-02, -1.002e-02, 2.165e-03, -3.424e-04, 3.84e-05, -2.873e-06, 1.34e-07, -3.504e-09, 3.913e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800878B2/embodiment-1")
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
