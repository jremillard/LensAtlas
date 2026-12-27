"""US10627600B2/embodiment-3: miniature camera lens, 7 elements, 3.7 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.7 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.946, 0.324, (1.545, 56.1)),  # 1
    (3.928, 0.049, None),
    (INF, 0.14, None),  # 3: stop
    (4.721, 0.596, (1.544, 56)),
    (-3.35, 0.03, None),  # 5
    (3.367, 0.24, (1.669, 19.5)),
    (1.846, 0.478, None),
    (4.729, 0.267, (1.669, 19.5)),
    (3.892, 0.165, None),
    (-4.271, 0.658, (1.544, 56)),  # 10
    (-1.256, 0.03, None),
    (9.571, 0.33, (1.566, 37.4)),
    (4.21, 0.354, None),
    (1.909, 0.369, (1.534, 55.9)),
    (0.984, 0.8, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.191, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.49938, -7.4707e-02, 1.0997e-03, -3.8021e-02, 3.6889e-02, -8.7982e-03, 0.0, 0.0),
    2: (-5.3093, -1.0863e-01, -3.4731e-02, 7.2587e-02, -3.0546e-02, 8.4068e-03, 0.0, 0.0),
    4: (2.3435, -7.5575e-02, -3.9785e-02, 7.6134e-02, -2.581e-02, -4.4951e-03, 0.0, 0.0),
    5: (-35.318, -1.1679e-01, 9.3688e-02, -1.0322e-01, 5.6974e-02, -1.5616e-02, 0.0, 0.0),
    6: (4.3362, -1.3269e-01, 1.2744e-01, -1.5509e-01, 6.7556e-02, -8.586e-03, 0.0, 0.0),
    7: (0.41146, -1.8079e-01, 1.7479e-01, -1.8949e-01, 9.4704e-02, -2.175e-02, 7.2002e-04, 0.0),
    8: (6.6589, -1.7288e-01, 1.0423e-01, -1.5627e-01, 1.3901e-01, -6.8433e-02, 1.2914e-02, 0.0),
    9: (2.2631, -2.2913e-01, 2.4867e-01, -2.9974e-01, 2.0853e-01, -7.9469e-02, 1.273e-02, 0.0),
    10: (-2.0103, -1.8121e-01, 4.5214e-01, -5.7128e-01, 4.4767e-01, -2.0472e-01, 5.0606e-02, -5.3152e-03),
    11: (-1.0831, 1.0856e-01, -1.6881e-01, 1.8934e-01, -1.3432e-01, 6.7134e-02, -1.8533e-02, 1.9994e-03),
    12: (-99.0, 2.4601e-01, -4.1763e-01, 3.2356e-01, -1.4948e-01, 4.1485e-02, -6.7818e-03, 5.1556e-04),
    13: (1.2834, 1.2571e-01, -2.8574e-01, 2.0235e-01, -7.6983e-02, 1.6202e-02, -1.7606e-03, 7.6848e-05),
    14: (-5.7009, -2.2999e-01, 4.1868e-02, 1.0594e-02, -4.9313e-03, 7.4408e-04, -5.1503e-05, 1.3751e-06),
    15: (-3.3791, -1.8198e-01, 9.0926e-02, -2.7974e-02, 5.3177e-03, -6.0849e-04, 3.8262e-05, -1.0098e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-3")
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
