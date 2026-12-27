"""US10466444B2/embodiment-4: miniature camera lens, 6 elements, 7.48 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 7.48 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.82, None),  # 1
    (1.969, 0.932, (1.545, 56.1)),
    (7.782, 0.06, None),
    (3.634, 0.22, (1.669, 19.5)),
    (2.167, 0.479, None),  # 5
    (INF, -0.419, None),  # 6: stop
    (2.116, 0.644, (1.544, 56)),
    (3.933, 0.785, None),
    (-34.388, 0.25, (1.614, 26)),
    (2.804, 0.314, None),  # 10
    (INF, 1.098, None),
    (-3.426, 0.765, (1.669, 19.5)),
    (-1.727, 0.069, None),
    (-1.585, 0.28, (1.544, 56)),
    (-3.786, 0.3, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.507, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12427, -5.4647e-03, 3.4159e-03, -4.459e-03, 2.3188e-03, -6.3209e-04, 0.0, 0.0),
    3: (-46.432, 5.3441e-04, 5.3474e-02, -3.8548e-02, 1.2003e-02, -1.9942e-03, 1.6418e-04, 0.0),
    4: (-64.621, 5.5397e-02, 7.0484e-03, -3.1165e-02, 2.1184e-02, -5.6625e-03, 4.7338e-04, 0.0),
    5: (-23.406, 5.3732e-02, 2.6298e-01, -5.3884e-01, 4.6702e-01, -1.8676e-01, 2.8101e-02, 0.0),
    7: (-11.353, -7.3393e-04, 4.1752e-01, -7.3824e-01, 6.2443e-01, -2.5638e-01, 4.0739e-02, 0.0),
    8: (-2.8393, -4.1264e-02, 4.1855e-02, -6.8437e-02, 5.7464e-02, -2.7962e-02, 5.7185e-03, 0.0),
    9: (37.835, -2.2301e-01, 5.6495e-04, 2.609e-01, -4.6654e-01, 3.5736e-01, -1.0633e-01, 0.0),
    10: (-2.103, -1.0458e-01, 3.7938e-02, 3.267e-01, -5.7338e-01, 4.664e-01, -1.4819e-01, 0.0),
    12: (-0.37098, -2.3303e-04, -3.0097e-02, 3.4077e-02, -1.7257e-02, 4.6605e-03, -4.7602e-04, 0.0),
    13: (-0.76908, 3.6419e-02, -7.4815e-02, 5.4062e-02, -1.9628e-02, 3.8913e-03, -2.9399e-04, 0.0),
    14: (-1.779, 1.2877e-02, -3.0177e-02, 6.8052e-03, 2.6539e-03, -1.2386e-03, 2.7134e-04, -2.8557e-05),
    15: (0.84077, -3.135e-02, 5.7078e-02, -5.4177e-02, 2.3888e-02, -5.4925e-03, 6.0075e-04, -1.9846e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-4")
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
