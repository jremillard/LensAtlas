"""US8576503B2/embodiment-1: miniature camera lens, 4 elements, 3.13 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.13 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.109, None),  # 1: stop
    (1.27368, 0.498, (1.544, 55.9)),
    (15.5763, 0.123, None),
    (-42.0875, 0.279, (1.634, 23.8)),
    (3.7848, 0.492, None),  # 5
    (-1.35495, 0.37, (1.544, 55.9)),
    (-2.52101, 0.05, None),
    (1.11956, 1.027, (1.53, 55.8)),
    (1.50126, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.802101, 5.86953e-02, -1.46725e-01, 6.88119e-01, -1.61679e+00, -1.99874e-09),
    3: (-1.0, -9.91439e-02, -8.99089e-01, 1.54539e+00, -2.1768e+00, 3.3095e-10),
    4: (-1.0, -1.42409e-01, -1.13682e+00, 1.97931e+00, -1.44628e+00, -1.16482e-09),
    5: (3.24301, 7.62741e-02, -6.44947e-01, 1.39383e+00, -9.75374e-01, 4.15705e-01),
    6: (-20.0, -6.09553e-02, -6.24716e-02, -3.83171e-02, 5.2245e-03, -1.19973e-01),
    7: (3.36744, -2.75154e-01, 4.42943e-01, -2.82523e-01, 8.58157e-02, 1.2667e-02),
    8: (-9.81807, -2.27378e-01, 1.43656e-01, -3.85637e-02, 3.66873e-03, 0.0),
    9: (-1.84258, -1.87621e-01, 8.22161e-02, -2.74343e-02, 5.27017e-03, -4.38663e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-1")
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
