"""US10678025B2/embodiment-7: wide-angle lens, 7 elements, 3.13 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.13 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.695, 0.681, (1.534, 55.9)),  # 1
    (-9.71, 0.03, None),
    (1.854, 0.305, (1.669, 19.5)),
    (1.738, 0.228, None),
    (INF, 0.092, None),  # 5: stop
    (11.34, 0.89, (1.582, 30.2)),
    (-1.306, 0.03, None),
    (-1.702, 0.22, (1.66, 20.4)),
    (-68.822, 0.299, None),
    (-2.244, 0.706, (1.544, 56)),  # 10
    (-0.89, 0.032, None),
    (-4.588, 0.508, (1.544, 56)),
    (-21.296, 0.124, None),
    (1.623, 0.427, (1.544, 56)),
    (0.856, 0.74, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.7173, 3.2731e-02, -1.3188e-02, 3.4881e-03, -6.2316e-04, 5.7419e-05, -1.9509e-06, 0.0),
    2: (-38.715, 7.5033e-03, -2.2521e-03, 2.9449e-04, -4.2441e-05, 3.6571e-06, 0.0, 0.0),
    3: (-6.2037, -2.3537e-03, -1.0357e-01, 9.8993e-02, -2.8795e-02, -2.9515e-04, 0.0, 0.0),
    4: (-5.3442, 1.0547e-02, -2.0724e-01, 2.8294e-01, -1.3627e-01, 0.0, 0.0, 0.0),
    6: (20.0, -3.8919e-02, -3.2738e-02, 1.1923e-02, -1.8543e-01, 0.0, 0.0, 0.0),
    7: (-1.0882, -3.4345e-02, 3.956e-02, -3.2879e-01, 4.018e-01, -1.9426e-01, 0.0, 0.0),
    8: (-3.9733, -2.4672e-01, 4.864e-01, -1.0819e+00, 1.3274e+00, -7.8398e-01, 1.8077e-01, 0.0),
    9: (-1.0, -1.1801e-01, 2.0387e-01, -2.1883e-01, 1.51e-01, -5.5408e-02, 8.0892e-03, 0.0),
    10: (-4.1271, -1.2797e-01, 1.1033e-01, -5.5812e-03, -4.565e-03, -3.8291e-03, 2.3725e-03, -3.5038e-04),
    11: (-3.9923, -2.6488e-01, 3.2367e-01, -3.2348e-01, 2.1359e-01, -7.2883e-02, 1.1975e-02, -7.5939e-04),
    12: (0.17435, 2.1734e-01, -1.4012e-01, 5.3172e-02, -1.2633e-02, 1.5822e-03, -7.0172e-05, -1.1805e-06),
    13: (16.605, 1.1962e-01, -7.6102e-02, 2.835e-02, -7.5408e-03, 1.3171e-03, -1.3458e-04, 5.9913e-06),
    14: (-4.9173, -2.9804e-02, -1.2877e-02, 7.1227e-03, -1.2788e-03, 1.0412e-04, -3.4842e-06, 2.1827e-08),
    15: (-3.4395, -4.379e-02, 9.8759e-03, -2.3817e-03, 5.0315e-04, -6.136e-05, 3.698e-06, -8.6494e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-7")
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
