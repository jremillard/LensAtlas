"""US10502931B2/embodiment-4: miniature camera lens, 7 elements, 4.73 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.73 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.289, 0.18, (1.584, 28.2)),  # 1
    (-2.355, 0.05, None),
    (1.568, 0.386, (1.559, 40.4)),
    (1.454, 0.229, None),
    (INF, 0.05, None),  # 5: stop
    (2.219, 0.554, (1.544, 55.9)),
    (-4.185, 0.086, None),
    (47.943, 0.428, (1.671, 19.5)),
    (2.84, 0.496, None),
    (-12.722, 0.313, (1.66, 20.3)),  # 10
    (-8.928, 0.083, None),
    (-4.586, 0.426, (1.544, 55.9)),
    (-5.136, 0.311, None),
    (2.488, 1.059, (1.535, 56.3)),
    (1.926, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.789, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-15.019, -3.4876e-03, -2.5505e-03, 1.0135e-07, 2.4879e-04, 4.8583e-08, 0.0, 0.0),
    2: (-13.559, -1.255e-03, -3.2167e-03, -3.5043e-04, 4.021e-04, -9.8993e-12, -1.2959e-12, 0.0),
    3: (-1.7352, -5.2075e-02, 1.7785e-02, -1.4573e-02, -7.9178e-04, 0.0, 0.0, 0.0),
    4: (-1.4853, -8.7886e-02, -1.7861e-02, -1.3546e-02, 6.0961e-03, 0.0, 0.0, 0.0),
    6: (-2.0022, 3.7206e-02, -6.5578e-02, -1.4121e-02, 1.5773e-02, 0.0, 0.0, 0.0),
    7: (-84.126, 5.354e-02, -2.1318e-01, 1.8797e-01, -5.4489e-02, 1.6948e-11, 0.0, 0.0),
    8: (-89.422, 1.0812e-01, -3.8882e-01, 4.6502e-01, -2.3175e-01, 4.0732e-02, 0.0, 0.0),
    9: (3.6279, -3.6109e-02, -8.9383e-02, 1.236e-01, -6.1046e-02, 7.2715e-03, 2.4886e-07, 0.0),
    10: (61.854, -2.2273e-02, -6.9329e-02, 6.2979e-02, 1.8181e-02, -2.0705e-02, 2.4865e-03, 0.0),
    11: (16.641, -7.8625e-02, 4.0575e-02, -4.1545e-02, 3.9301e-02, -7.0796e-03, -1.772e-03, 0.0),
    12: (7.0856, -8.7559e-02, 3.058e-01, -2.6245e-01, 1.1118e-01, -2.0996e-02, 1.2059e-03, 0.0),
    13: (-5.5071, -2.3596e-01, 4.0198e-01, -2.4592e-01, 7.3425e-02, -8.8333e-03, 5.7505e-05, 0.0),
    14: (-1.6867, -3.1653e-01, 2.5571e-01, -1.4439e-01, 5.3836e-02, -1.2368e-02, 1.5585e-03, -8.1915e-05),
    15: (-4.3549, -1.0636e-01, 5.5241e-02, -2.1178e-02, 5.3443e-03, -8.5437e-04, 7.7978e-05, -3.1254e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-4")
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
