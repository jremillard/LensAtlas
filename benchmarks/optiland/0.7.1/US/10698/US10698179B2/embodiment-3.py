"""US10698179B2/embodiment-3: miniature camera lens, 7 elements, 4.21 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.191, None),  # 1: stop
    (2.632, 0.346, (1.544, 56)),
    (5.293, 0.101, None),
    (3.356, 0.2, (1.688, 18.7)),
    (2.414, 0.191, None),  # 5
    (4.626, 0.701, (1.544, 56)),
    (-4.637, 0.63, None),
    (-2.602, 0.28, (1.669, 19.5)),
    (-3.822, 0.079, None),
    (4.065, 0.308, (1.529, 45.4)),  # 10
    (5.525, 0.437, None),
    (3.395, 0.757, (1.544, 56)),
    (3.636, 0.342, None),
    (1.801, 0.379, (1.515, 56.5)),
    (1.171, 0.6, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.4185, -1.3965e-02, 3.2068e-02, -2.1208e-01, 5.211e-01, -8.2296e-01, 8.1986e-01, -4.943e-01, 1.6566e-01, -2.3704e-02),
    3: (-31.761, 6.7415e-03, -3.709e-02, 2.531e-02, -2.2279e-01, 5.5532e-01, -6.5463e-01, 4.3466e-01, -1.5711e-01, 2.4146e-02),
    4: (-20.0, -7.1231e-03, 3.7383e-02, -1.2098e-01, 4.0532e-04, 3.1898e-01, -4.7174e-01, 3.3153e-01, -1.2206e-01, 1.8764e-02),
    5: (-8.5285, -2.1385e-02, 6.0532e-02, -1.0009e-01, -3.4939e-02, 2.9794e-01, -4.1613e-01, 2.8998e-01, -1.0465e-01, 1.543e-02),
    6: (-90.0, 5.7982e-02, -1.8399e-01, 4.0171e-01, -7.7496e-01, 1.0659e+00, -9.7899e-01, 5.6096e-01, -1.7735e-01, 2.3326e-02),
    7: (-90.0, -1.5646e-01, 1.6327e-01, -2.5347e-01, 3.2507e-01, -3.3e-01, 2.4039e-01, -1.1506e-01, 3.209e-02, -3.9051e-03),
    8: (-0.090187, -8.996e-02, 2.4752e-02, 5.1813e-02, -2.7216e-02, -5.0276e-02, 7.1891e-02, -3.9816e-02, 1.0767e-02, -1.2009e-03),
    9: (-30.438, -1.4975e-01, 8.0709e-02, -4.4895e-02, 7.8584e-02, -9.6976e-02, 6.2085e-02, -2.1492e-02, 3.8197e-03, -2.6863e-04),
    10: (1.7183, 4.014e-02, -7.0505e-03, -1.2103e-01, 1.8806e-01, -1.4609e-01, 6.7069e-02, -1.8762e-02, 2.9985e-03, -2.1452e-04),
    11: (-1.777, 6.9461e-02, 1.0513e-02, -1.4053e-01, 1.7015e-01, -1.0537e-01, 3.8306e-02, -8.268e-03, 9.8607e-04, -5.0369e-05),
    12: (0.0, -5.4736e-03, -4.4811e-02, 3.0265e-02, -1.3342e-02, 5.1504e-04, 2.0786e-03, -8.5005e-04, 1.4322e-04, -9.4263e-06),
    13: (-0.77691, 4.0466e-02, -8.0765e-02, 6.1659e-02, -3.1504e-02, 1.0461e-02, -2.1393e-03, 2.5578e-04, -1.6308e-05, 4.2766e-07),
    14: (-7.2521, -1.0754e-01, 9.879e-03, 6.4919e-04, 3.9311e-03, -1.8233e-03, 3.3412e-04, -3.075e-05, 1.4236e-06, -2.6703e-08),
    15: (-1.1286, -2.7227e-01, 1.4243e-01, -5.9391e-02, 1.7299e-02, -3.282e-03, 3.965e-04, -2.945e-05, 1.2266e-06, -2.1929e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698179B2/embodiment-3")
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
