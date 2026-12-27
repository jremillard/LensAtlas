"""US11703665B2/embodiment-5: wide-angle lens, 6 elements, 3.35 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.35 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.2086, 0.37, (1.566, 37.4)),  # 1
    (5.3498, 0.082, None),
    (INF, 0.212, None),  # 3: stop
    (-5.9712, 0.45, (1.544, 56)),
    (-1.5887, -0.281, None),  # 5
    (INF, 0.311, None),
    (16.1474, 0.26, (1.686, 18.4)),
    (3.0333, 0.566, None),
    (-1.6044, 0.759, (1.614, 26)),
    (-1.1231, 0.03, None),  # 10
    (-4.0839, 0.804, (1.566, 37.4)),
    (-0.7965, 0.138, None),
    (-1.6137, 0.4, (1.639, 23.5)),
    (1.3574, 0.68, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (2.47497, -4.5969241e-02, -4.1376612e-02, 1.1801115e-02, -8.8031965e-02, 4.1331875e-02, 0.0, 0.0, 0.0, 0.0),
    2: (5.66992, -3.8716934e-02, -2.7680666e-02, -9.4696892e-02, 8.667527e-02, 2.6974309e-03, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.1687464e-02, -7.9370881e-02, -1.2723581e-01, 2.5131497e-01, -4.7906977e-01, 2.1832069e-01, 0.0, 0.0, 0.0),
    5: (-0.718499, -2.6741347e-02, -2.0585866e-01, 4.2662918e-01, -1.0020619e+00, 1.1466443e+00, -5.7792355e-01, 0.0, 0.0, 0.0),
    7: (0.0, -2.1214179e-01, 4.8434748e-02, -1.1531082e-01, 9.1069622e-02, -9.6248141e-02, 1.0210005e-01, -5.8503927e-02, 0.0, 0.0),
    8: (-0.0339778, -1.9046781e-01, 1.5380213e-01, -1.9085001e-01, 2.0442507e-01, -1.5538637e-01, 8.138157e-02, -2.6080532e-02, 3.7072188e-03, 0.0),
    9: (-3.65211, -4.0201294e-02, -3.1875729e-02, 4.8819171e-02, 2.4068377e-02, -1.0362732e-01, 9.9989864e-02, -4.0894087e-02, 6.1237001e-03, 0.0),
    10: (-2.17419, 2.2594265e-01, -3.4676544e-01, 2.2843391e-01, -1.2218864e-01, 6.9539168e-02, -3.4023361e-02, 9.7139653e-03, -1.0965455e-03, 0.0),
    11: (-28.6081, 1.0883456e-01, 1.10776e-02, -1.1723396e-01, 1.0856195e-01, -5.3615815e-02, 1.6255903e-02, -3.031915e-03, 3.1838746e-04, -1.432364e-05),
    12: (-4.37424, -1.257499e-01, 3.4297419e-01, -3.2931905e-01, 1.7137951e-01, -5.3406047e-02, 1.0265524e-02, -1.1961358e-03, 7.7674499e-05, -2.1615136e-06),
    13: (-20.6913, 2.0492745e-01, -2.3129051e-01, 1.1035753e-01, -2.9583747e-02, 4.9103322e-03, -5.1790016e-04, 3.3924759e-05, -1.2624102e-06, 2.0438398e-08),
    14: (-1.00333, -1.446409e-01, 3.691925e-02, -6.4804038e-03, 7.1217962e-04, -3.7372077e-05, -9.8413587e-07, 2.6665688e-07, -1.450694e-08, 2.7334427e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-5")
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
