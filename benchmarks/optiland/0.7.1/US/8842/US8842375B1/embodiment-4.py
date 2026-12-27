"""US8842375B1/embodiment-4: miniature camera lens, 5 elements, 3.83 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.354, None),  # 1: stop
    (1.538, 0.506, (1.544, 55.9)),
    (3.429, 0.359, None),
    (2.955, 0.217, (1.65, 21.4)),
    (1.964, 0.194, None),  # 5
    (-134.429, 0.519, (1.544, 55.9)),
    (-1.969, 0.287, None),
    (-0.88, 0.342, (1.65, 21.4)),
    (-1.238, 0.101, None),
    (1.641, 0.74, (1.535, 55.7)),  # 10
    (1.469, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.73, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.5461, 1.2682e-01, -9.2932e-03, 1.2569e-02, -3.0793e-02, 7.0917e-02, -3.7744e-02, 0.0),
    3: (-0.29388, -1.1977e-02, -2.3613e-02, 1.3356e-01, -2.9604e-01, 3.1715e-01, -1.5632e-01, 0.0),
    4: (-30.0, -9.9149e-02, -1.6259e-01, -2.6947e-02, 2.4565e-01, -2.7446e-01, 7.2818e-02, 0.0),
    5: (2.1655, -2.3433e-01, 1.0188e-01, -3.2892e-01, 5.4603e-01, -4.6602e-01, 1.3672e-01, 0.0),
    6: (-1.0, -2.9081e-02, 1.3121e-02, 1.2942e-01, -1.2147e-01, 3.9195e-02, -9.8178e-03, 0.0),
    7: (-5.035, -1.0571e-01, -1.452e-01, 4.2671e-01, -2.3102e-01, 3.2912e-02, 1.0574e-03, 0.0),
    8: (-3.4298, -1.4037e-02, -6.2205e-01, 1.5221e+00, -1.3462e+00, 5.4974e-01, -8.8302e-02, 0.0),
    9: (-7.0394, -3.584e-01, 3.1803e-01, -1.4434e-01, 8.627e-02, -3.6101e-02, 5.3758e-03, 0.0),
    10: (-3.2175, -4.0521e-01, 2.7583e-01, -1.5072e-01, 5.3033e-02, -9.0915e-03, 4.9631e-04, 1.5614e-05),
    11: (-0.61528, -2.7123e-01, 1.1586e-01, -4.3232e-02, 1.0625e-02, -1.6835e-03, 1.5564e-04, -7.0308e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-4")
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
