"""US11630289B2/embodiment-1: miniature camera lens, 5 elements, 7.5 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 7.5 / 2.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.515, None),  # 1
    (12.73, 1.232, (1.545, 56.1)),
    (-8.322, 2.29, None),
    (-46.085, 0.372, (1.544, 56)),
    (1.992, 5.787, None),  # 5
    (INF, -0.394, None),  # 6: stop
    (3.272, 2.502, (1.544, 56)),
    (-4.542, 0.427, None),
    (-4.198, 0.542, (1.686, 18.4)),
    (34.259, 1.397, None),  # 10
    (19.082, 0.854, (1.686, 18.4)),
    (-12.033, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 3.2047e-03, -1.9268e-04, 3.8338e-05, -2.6068e-06, -3.2172e-08, 1.1975e-08, 0.0),
    3: (0.0, 7.1078e-03, -8.6847e-04, 1.6573e-04, -2.29e-05, 1.7386e-06, -5.0355e-08, 0.0),
    4: (0.0, -7.619e-02, 4.5462e-02, -2.1017e-02, 6.5079e-03, -1.1826e-03, 9.4223e-05, 0.0),
    5: (0.0, -1.1372e-01, 5.6887e-02, -2.9369e-02, 9.7107e-03, -1.9181e-03, 1.5461e-04, 0.0),
    7: (0.0, -4.279e-03, 1.3359e-03, -1.3549e-03, 7.8283e-04, -2.3273e-04, 2.8475e-05, -3.4129e-07),
    8: (0.0, 7.0203e-03, 3.8251e-03, -6.4021e-03, 5.2091e-03, -2.3084e-03, 5.3734e-04, -5.106e-05),
    9: (0.0, 6.3622e-02, -3.4629e-02, 1.4537e-02, -4.2245e-03, 7.7101e-04, -6.4609e-05, 0.0),
    10: (0.0, 7.0316e-02, -3.7496e-02, 1.7154e-02, -7.885e-03, 3.1222e-03, -7.9131e-04, 8.7752e-05),
    11: (0.0, 1.6736e-02, -1.1716e-02, 5.8994e-03, -3.2712e-03, 1.1961e-03, -2.6e-04, 2.3273e-05),
    12: (0.0, 7.1574e-03, -4.9477e-03, 1.0448e-03, -2.2425e-04, -3.402e-06, 3.2643e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11630289B2/embodiment-1")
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
