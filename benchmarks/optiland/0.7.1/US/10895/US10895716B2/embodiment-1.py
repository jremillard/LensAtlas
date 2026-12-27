"""US10895716B2/embodiment-1: miniature camera lens, 6 elements, 4.15 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.383, None),  # 1: stop
    (1.537, 0.627, (1.545, 56.1)),
    (7.053, 0.136, None),
    (-197.441, 0.203, (1.669, 19.4)),
    (6.878, 0.167, None),  # 5
    (INF, 0.117, None),
    (-200.0, 0.42, (1.582, 30.2)),
    (-18.217, 0.136, None),
    (39.463, 0.277, (1.669, 19.4)),
    (7.605, 0.365, None),  # 10
    (7.016, 0.551, (1.582, 30.2)),
    (-2.289, 0.464, None),
    (-3.044, 0.417, (1.582, 30.2)),
    (2.527, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.50778, 1.5094e-02, 6.0696e-03, 2.2002e-02, -7.796e-02, 8.5826e-02, -4.0589e-02, 0.0, 0.0, 0.0),
    3: (12.307, -5.4005e-02, 3.9491e-03, 1.4941e-02, -4.7836e-02, 4.6386e-02, -2.4414e-02, 0.0, 0.0, 0.0),
    4: (-99.0, -5.7412e-02, 9.4342e-02, 1.4191e-01, -4.1906e-01, 4.625e-01, -1.8355e-01, 0.0, 0.0, 0.0),
    5: (2.5742, -9.9115e-03, 4.0861e-02, 3.6339e-01, -8.1273e-01, 8.1421e-01, -2.6567e-01, 0.0, 0.0, 0.0),
    7: (90.0, -1.112e-01, 1.2202e-01, -6.7455e-01, 1.3543e+00, -1.4951e+00, 6.866e-01, 0.0, 0.0, 0.0),
    8: (-80.471, -2.1235e-01, 3.437e-01, -7.2954e-01, 7.3924e-01, -4.2417e-01, 1.1925e-01, 0.0, 0.0, 0.0),
    9: (-64.345, -4.0023e-01, 6.3185e-01, -7.2499e-01, 4.7233e-01, -1.538e-01, 2.9147e-02, -7.9176e-03, 0.0, 0.0),
    10: (-21.131, -3.166e-01, 3.6548e-01, -3.0525e-01, 2.0072e-01, -8.3631e-02, 1.7527e-02, -1.2739e-03, 0.0, 0.0),
    11: (-92.875, 3.6741e-02, -1.3574e-01, 1.2337e-01, -8.293e-02, 4.1496e-02, -1.433e-02, 2.8923e-03, -2.4485e-04, 0.0),
    12: (-0.26746, 1.6783e-01, -1.4882e-01, 5.3039e-02, 6.308e-03, -1.1375e-02, 3.8031e-03, -5.637e-04, 3.2336e-05, 0.0),
    13: (-0.017702, -1.2564e-02, -1.2123e-01, 1.1831e-01, -4.9417e-02, 1.1876e-02, -1.7667e-03, 1.616e-04, -8.3628e-06, 1.8787e-07),
    14: (-1.0, -1.5254e-01, 5.674e-02, -1.6296e-02, 3.8408e-03, -7.5859e-04, 1.113e-04, -1.059e-05, 5.6971e-07, -1.3063e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-1")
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
