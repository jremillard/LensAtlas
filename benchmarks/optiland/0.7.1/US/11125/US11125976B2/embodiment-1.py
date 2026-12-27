"""US11125976B2/embodiment-1: wide-angle lens, 4 elements, 1.15 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.15 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.333, 0.193, (1.545, 56.1)),  # 1
    (-1.719, 0.173, None),
    (INF, 0.078, None),  # 3: stop
    (-73.302, 0.2, (1.66, 20.4)),
    (27.027, 0.046, None),  # 5
    (68.827, 0.783, (1.544, 56)),
    (-0.616, 0.03, None),
    (0.71, 0.28, (1.66, 20.4)),
    (0.485, 0.23, None),
    (INF, 0.2, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-24.222, 3.5493e-01, -6.8296e-01, 5.8195e-01, -1.6164e-01, -1.1578e-02, 0.0, 0.0),
    2: (-87.546, 4.2045e-01, -1.4553e+00, 2.0964e+00, -1.0886e+00, 8.7956e-02, 0.0, 0.0),
    4: (-99.0, -9.4598e-03, -1.6988e+01, 1.2588e+02, -5.4315e+02, 0.0, 0.0, 0.0),
    5: (25.938, 1.6913e+00, -2.0159e+01, 7.9089e+01, -1.4327e+02, 0.0, 0.0, 0.0),
    6: (-99.0, 2.8198e+00, -2.2208e+01, 9.5391e+01, -2.2759e+02, 2.8364e+02, -1.4199e+02, 0.0),
    7: (-1.9644, -7.708e-02, -5.8183e+00, 3.5099e+01, -1.0013e+02, 1.3505e+02, -6.3463e+01, 0.0),
    8: (-2.8415, -2.9316e-01, -2.0114e+00, 8.9275e+00, -1.8867e+01, 1.4554e+01, 1.1175e+00, -3.9465e+00),
    9: (-1.78, -1.0339e+00, 1.9201e+00, -3.1143e+00, 3.0346e+00, -1.5755e+00, 3.4195e-01, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125976B2/embodiment-1")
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
