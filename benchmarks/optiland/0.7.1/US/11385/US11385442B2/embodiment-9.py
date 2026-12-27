"""US11385442B2/embodiment-9: wide-angle lens, 7 elements, 2.63 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.63 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.86, 0.2, (1.53, 55.8)),  # 1
    (4.664, 0.62, None),
    (-8.646, 0.459, (1.544, 55.9)),
    (-74.349, 0.05, None),
    (INF, 0.05, None),  # 5: stop
    (1.416, 0.779, (1.544, 55.9)),
    (-3.226, 0.131, None),
    (5.012, 0.265, (1.725, 17.5)),
    (1.952, 0.465, None),
    (-46.485, 0.264, (1.583, 30.2)),  # 10
    (-16.84, 0.252, None),
    (-1.937, 0.497, (1.544, 55.9)),
    (-0.764, 0.123, None),
    (2.143, 0.355, (1.583, 30.2)),
    (0.78, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-17.758, 1.1522e-01, -1.156e-01, 4.7449e-02, -2.2182e-02, 1.3397e-02, -4.404e-03, 5.1952e-04, 0.0),
    2: (-24.207, 2.035e-01, -1.2849e-01, 2.1058e-02, -8.0574e-03, 9.71e-03, 0.0, 0.0, 0.0),
    3: (-1.1069, 5.3467e-02, -7.7906e-02, 2.6558e-03, 2.4964e-02, -7.609e-03, 0.0, 0.0, 0.0),
    4: (-13.405, -2.4106e-01, 2.7321e-01, -3.2947e-01, 2.3958e-01, -7.2608e-02, 0.0, 0.0, 0.0),
    6: (-6.6366, 2.8931e-02, 6.2533e-03, -6.8383e-02, 4.7587e-02, -1.1056e-02, 0.0, 0.0, 0.0),
    7: (-4.7325, 1.4941e-01, -4.1117e-01, 4.4494e-01, -2.5367e-01, 5.6853e-02, 0.0, 0.0, 0.0),
    8: (-0.87601, 6.7944e-02, -4.4399e-01, 6.1037e-01, -3.6138e-01, 9.2486e-02, -8.0739e-03, 0.0, 0.0),
    9: (0.81482, -5.4999e-02, -1.6239e-01, 2.2673e-01, -1.0375e-01, 8.1545e-03, 5.4801e-04, 0.0, 0.0),
    10: (-89.998, 3.6826e-02, -2.7382e-01, 3.2229e-01, -1.4675e-01, -3.2405e-02, 5.8454e-02, -1.5429e-02, 0.0),
    11: (-32.746, 2.7201e-02, -1.4593e-01, 1.1155e-01, -1.9327e-01, 2.7906e-01, -1.6913e-01, 3.6815e-02, 0.0),
    12: (0.62296, -7.0532e-02, 7.9701e-01, -1.4808e+00, 1.312e+00, -5.2202e-01, 3.291e-02, 3.5887e-02, -7.6691e-03),
    13: (-4.3832, -3.4828e-01, 8.7123e-01, -1.2077e+00, 1.0217e+00, -5.0426e-01, 1.4074e-01, -2.0391e-02, 1.1637e-03),
    14: (-0.2231, 1.585e-03, -2.3064e-01, 2.063e-01, -9.9584e-02, 2.8937e-02, -5.0041e-03, 4.7428e-04, -1.9053e-05),
    15: (-3.8002, -4.1795e-02, -3.5354e-02, 3.6202e-02, -1.5953e-02, 4.0127e-03, -5.9892e-04, 4.9535e-05, -1.7472e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11385442B2/embodiment-9")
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
