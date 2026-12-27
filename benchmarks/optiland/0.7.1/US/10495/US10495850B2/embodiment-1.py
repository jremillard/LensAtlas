"""US10495850B2/embodiment-1: miniature camera lens, 6 elements, 4.01 mm, f/2.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.01 / 2.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.863, 1.003, (1.729, 54.7)),  # 1
    (3.2, 3.004, None),
    (4.591, 2.608, (1.772, 49.6)),
    (-24.626, 0.136, None),
    (INF, 0.128, None),  # 5: stop
    (7.129, 0.4, (1.66, 20.4)),
    (2.631, 0.14, None),
    (4.684, 1.741, (1.544, 56)),
    (-2.36, 0.04, None),
    (2.584, 0.47, (1.566, 37.4)),  # 10
    (1.884, 1.359, None),
    (7.187, 0.46, (1.614, 26)),
    (2.53, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.473, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-56.277, -5.1924e-02, 2.8564e-02, -1.5034e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-1.4614, -7.9946e-02, 3.874e-02, -7.7979e-03, -9.6898e-04, 2.9739e-05, 0.0, 0.0),
    8: (-48.623, 3.6478e-02, -4.7279e-02, 3.9218e-02, -1.3903e-02, 1.8766e-03, 0.0, 0.0),
    9: (-0.76724, -8.068e-03, 1.8218e-03, -2.2773e-03, 1.4758e-03, -5.868e-04, 1.2402e-04, 0.0),
    10: (-8.5255, 1.3719e-02, -2.5396e-02, 1.1408e-02, -3.7403e-03, 6.774e-04, -5.2944e-05, 0.0),
    11: (-1.7859, -2.206e-02, -4.2431e-04, 1.5135e-03, -5.8729e-04, 1.2878e-04, -1.5004e-05, 7.0349e-07),
    12: (-4.872, -1.0137e-01, 3.4897e-02, -1.0429e-02, 2.4091e-03, -3.2791e-04, 2.3129e-05, -6.6249e-07),
    13: (-9.0108, -5.4324e-02, 1.7451e-02, -4.543e-03, 8.09e-04, -8.9832e-05, 5.6069e-06, -1.4917e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10495850B2/embodiment-1")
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
