"""US11137577B2/embodiment-10: camera lens, 6 elements, 10.2 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.2 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.885, None),  # 1: stop
    (2.902, 2.203, (1.545, 56.1)),
    (234.227, 0.307, None),
    (-6.105, 0.2, (1.614, 26)),
    (3.196, 0.049, None),  # 5
    (2.247, 0.723, (1.544, 56)),
    (11.051, 0.569, None),
    (-8.334, 0.2, (1.614, 26)),
    (4.082, 0.047, None),
    (3.495, 0.552, (1.669, 19.4)),  # 10
    (-14.234, 1.0, None),
    (-29.351, 0.277, (1.544, 56)),
    (7.805, 0.497, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.693, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.065457, -2.7932e-03, 1.5508e-03, -1.1827e-03, 4.2837e-04, -9.0772e-05, 9.0328e-06, -2.9253e-07),
    3: (-99.0, -2.6651e-03, 2.5605e-02, -3.7738e-02, 2.2575e-02, -7.1068e-03, 1.1783e-03, -8.0272e-05),
    4: (-29.767, 1.2516e-01, -1.0158e-01, 1.4283e-02, 1.9753e-02, -1.1896e-02, 2.8052e-03, -2.5312e-04),
    5: (3.0878, 1.389e-01, -1.2726e-01, 3.0025e-02, 2.0731e-02, -2.7892e-02, 1.3205e-02, -2.2565e-03),
    6: (0.94696, -3.0618e-03, -2.7353e-02, 3.5943e-02, -2.3662e-02, -3.8847e-03, 7.43e-03, -1.6789e-03),
    7: (27.796, 2.2288e-02, -2.9747e-02, 2.1578e-02, -1.7408e-03, -1.1561e-02, 6.728e-03, -1.1776e-03),
    8: (19.668, 9.7867e-02, -1.8748e-01, 1.1902e-01, -6.2671e-02, 2.5213e-02, -7.2343e-03, 1.0223e-03),
    9: (-60.114, 1.1997e-01, -1.9159e-01, 1.2821e-01, -8.8283e-02, 4.4044e-02, -1.1491e-02, 1.165e-03),
    10: (-6.4086, -5.9643e-02, 1.3543e-01, -1.3816e-01, 1.0136e-01, -4.9706e-02, 1.3677e-02, -1.532e-03),
    11: (-5.1751, -3.957e-02, 8.3693e-02, -1.1742e-01, 1.5629e-01, -1.0451e-01, 3.2296e-02, -3.7043e-03),
    12: (-0.50564, -1.955e-01, 7.9606e-02, -3.1623e-02, 6.6768e-03, -1.4001e-03, 0.0, 0.0),
    13: (-82.347, -1.5427e-01, 7.3077e-02, -2.9065e-02, 6.2374e-03, -6.2507e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-10")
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
