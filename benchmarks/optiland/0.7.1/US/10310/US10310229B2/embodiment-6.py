"""US10310229B2/embodiment-6: miniature camera lens, 4 elements, 4.44 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.44 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.911, 0.308, (1.544, 55.9)),  # 1
    (2.172, 0.073, None),
    (1.742, 0.605, (1.544, 55.9)),
    (32.336, 0.033, None),
    (INF, 0.035, None),  # 5: stop
    (6.672, 0.2, (1.671, 19.3)),
    (2.777, 0.452, None),
    (INF, 0.51, (1.671, 19.3)),
    (INF, 0.447, None),
    (INF, 0.476, (1.639, 23.3)),  # 10
    (INF, 0.273, None),
    (3.021, 0.698, (1.534, 55.9)),
    (1.691, 0.28, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.465, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.33098, -3.0693e-02, -5.0313e-03, -3.6581e-02, 4.0373e-02, -1.6004e-02, 2.1542e-03, 7.1206e-05),
    2: (-0.97672, -6.7929e-02, -5.2288e-02, 6.3529e-02, 7.9791e-03, -2.7892e-02, 1.0135e-02, -8.169e-04),
    3: (-0.87242, -1.4272e-02, -2.9823e-02, 5.4886e-02, 4.299e-03, -1.976e-02, 3.9181e-03, 0.0),
    4: (-89.099, -5.5246e-02, 1.2264e-01, -2.3226e-01, 2.8981e-01, -1.9344e-01, 5.0726e-02, 0.0),
    6: (-14.442, -9.7927e-02, 2.5231e-01, -2.9202e-01, 2.856e-01, -1.7578e-01, 4.8801e-02, 0.0),
    7: (-17.497, 4.6462e-02, 9.3545e-02, -7.5603e-02, 1.229e-01, -1.3356e-01, 7.8198e-02, 0.0),
    8: (-77.796, -7.0353e-02, 1.2682e-02, 5.0025e-03, -3.8969e-02, 5.6985e-02, -3.1323e-02, 1.2157e-03),
    9: (20.0, -5.8015e-02, -7.3117e-03, 3.2088e-02, -3.5555e-02, 2.4515e-02, -6.1625e-03, 0.0),
    10: (-1.0, -4.299e-02, -4.361e-02, 2.8042e-02, -5.7556e-02, 5.1654e-02, -2.6524e-02, 5.6334e-03),
    11: (-1.0, -1.0338e-01, 1.0272e-01, -9.8537e-02, 5.3786e-02, -1.8346e-02, 3.561e-03, -2.894e-04),
    12: (-5.5423, -2.5779e-01, 1.5532e-01, -5.5913e-02, 1.2602e-02, -1.7171e-03, 1.2981e-04, -4.2214e-06),
    13: (-5.9017, -9.6984e-02, 4.2408e-02, -1.3704e-02, 2.9463e-03, -4.0164e-04, 3.0558e-05, -9.7746e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-6")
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
