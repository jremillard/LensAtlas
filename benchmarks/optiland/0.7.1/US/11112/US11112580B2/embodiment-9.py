"""US11112580B2/embodiment-9: miniature camera lens, 8 elements, 6.24 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.24 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.724, None),  # 1
    (3.762, 1.185, (1.544, 56)),
    (-100.0, 0.035, None),
    (6.557, 0.291, (1.641, 20.1)),
    (4.013, 0.217, None),  # 5
    (INF, 0.485, None),  # 6: stop
    (17.071, 0.298, (1.692, 15.5)),
    (10.987, 0.106, None),
    (INF, 0.616, (1.544, 56)),
    (-8.364, 0.128, None),  # 10
    (-24.527, 0.459, (1.544, 56)),
    (-23.192, 0.482, None),
    (11.811, 0.502, (1.554, 45)),
    (4.536, 0.107, None),
    (2.048, 0.552, (1.544, 56)),  # 15
    (5.111, -0.148, None),
    (INF, 1.392, None),
    (58.994, 0.53, (1.548, 51.3)),
    (2.908, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.11022, -1.1174e-03, 1.4818e-03, -1.2027e-03, 5.1315e-04, -1.1525e-04, 1.3236e-05, -6.5011e-07, 0.0, 0.0),
    3: (-90.0, -9.6499e-04, 4.8638e-03, -2.2415e-03, 4.5538e-04, -4.5805e-05, 1.7544e-06, 0.0, 0.0, 0.0),
    4: (-10.18, -2.1673e-02, 1.244e-02, -4.5825e-03, 6.6504e-04, 1.2982e-05, -6.9872e-06, 0.0, 0.0, 0.0),
    5: (-8.8543, -1.2664e-02, 4.7385e-03, -2.9966e-03, 1.4864e-03, -5.3572e-04, 8.8802e-05, 0.0, 0.0, 0.0),
    7: (-42.969, -2.1308e-02, -6.3858e-03, 5.3949e-03, -3.4519e-03, 1.1026e-03, -1.2174e-04, 0.0, 0.0, 0.0),
    8: (-5.9622, -1.2736e-02, -1.6353e-02, 1.5734e-02, -8.2027e-03, 2.1699e-03, -2.2446e-04, 1.9627e-06, 0.0, 0.0),
    9: (0.0, 1.2324e-02, -3.2657e-02, 3.1045e-02, -1.5771e-02, 4.2346e-03, -5.502e-04, 2.7158e-05, 0.0, 0.0),
    10: (10.847, 5.6607e-02, -8.5056e-02, 5.7407e-02, -2.2146e-02, 4.8348e-03, -5.5701e-04, 2.7651e-05, 0.0, 0.0),
    11: (0.0, 7.906e-02, -9.9559e-02, 5.6787e-02, -1.8335e-02, 3.1413e-03, -2.4004e-04, 4.2558e-06, 0.0, 0.0),
    12: (52.421, 3.371e-02, -3.9375e-02, 1.5718e-02, -2.765e-03, -9.9338e-05, 1.1164e-04, -1.5023e-05, 6.5279e-07, 0.0),
    13: (0.0, 1.4333e-02, -1.239e-02, 3.3486e-03, -6.553e-04, 9.3823e-05, -9.4373e-06, 1.6867e-07, 3.4735e-08, 0.0),
    14: (-8.7992, -6.537e-02, 2.9611e-02, -1.0087e-02, 1.8637e-03, -7.2345e-05, -3.9823e-05, 8.1783e-06, -6.4987e-07, 1.9305e-08),
    15: (-1.0, -5.2992e-02, 1.7075e-02, -8.487e-03, 2.2645e-03, -3.6075e-04, 3.4772e-05, -1.8805e-06, 4.8364e-08, -3.6954e-10),
    16: (0.0, 4.2008e-02, -2.3841e-02, 4.8875e-03, -5.4797e-04, 2.8785e-05, 5.0495e-07, -1.6462e-07, 8.8328e-09, -1.6343e-10),
    18: (0.0, -6.3377e-02, 7.4952e-03, 4.6298e-04, -1.8359e-04, 1.9185e-05, -1.0504e-06, 3.2082e-08, -5.0109e-10, 2.8807e-12),
    19: (-0.75401, -6.2862e-02, 1.193e-02, -1.8682e-03, 2.1284e-04, -1.7302e-05, 9.8879e-07, -3.7402e-08, 8.2683e-10, -7.981e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-9")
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
