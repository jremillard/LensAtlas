"""US12782690B2/table-13: miniature camera lens, 7 elements, 1.468 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.468 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.716, None),  # 1: stop
    (8.324, 1.175, (2.0509, 26.94)),
    (2.731, 1.048, None),
    (0.992, 0.405, (1.5346, 55.69)),
    (0.635, 0.946, None),  # 5
    (4.037, 0.625, (1.6613, 20.37)),
    (7.301, 0.752, None),
    (-18.314, 1.736, (1.5928, 68.35)),
    (-2.008, 0.05, None),
    (4.0, 1.926, (1.5444, 55.82)),  # 10
    (-4.26, 0.03, None),
    (-4.993, 0.741, (1.661, 20.53)),
    (2.776, 0.421, None),
    (1.724, 1.37, (1.5444, 55.82)),
    (-15.67, 0.389, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.504, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    4: (-0.9028, -5.0001e-02, 8.6747e-03, -8.2771e-02, 7.0835e-02, -3.3327e-02, 1.1412e-02, -3.096e-03, 6.3965e-04, -9.1482e-05, 7.9259e-06, -2.9932e-07, -5.7538e-09, 6.3814e-10, 4.8461e-12),
    5: (-5.3717, 1.4977e+00, -4.5353e+00, 1.2391e+01, -2.7171e+01, 4.4493e+01, -5.3657e+01, 4.7652e+01, -3.1149e+01, 1.4888e+01, -5.116e+00, 1.2239e+00, -1.9207e-01, 1.7591e-02, -7.0092e-04),
    6: (6.3042, 3.967e-02, 3.1148e-01, -1.7855e+00, 7.1301e+00, -1.9367e+01, 3.7202e+01, -5.1528e+01, 5.1914e+01, -3.7998e+01, 1.996e+01, -7.3191e+00, 1.776e+00, -2.5587e-01, 1.6545e-02),
    7: (43.134, 8.5078e-02, -9.3124e-02, 5.3911e-01, -7.9077e-01, -2.031e+00, 1.2646e+01, -2.8316e+01, 3.5383e+01, -2.5904e+01, 1.0404e+01, -1.7717e+00, 6.4963e-05, 1.4246e-04, 3.5856e-05),
    10: (-3.3371, 5.2817e-03, -5.2037e-03, 4.425e-03, -2.4759e-03, 7.7914e-04, -9.1729e-05, -1.7307e-05, 6.0499e-06, -4.8687e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-163.55, -1.8373e-01, 1.1619e-02, 1.2178e-01, -1.087e-01, 4.6789e-02, -1.1543e-02, 1.6396e-03, -1.2204e-04, 3.5479e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-66.215, -2.0435e-01, 6.3557e-02, 7.5845e-02, -8.5393e-02, 3.9655e-02, -1.0342e-02, 1.5659e-03, -1.2738e-04, 4.2486e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-22.093, -8.1067e-02, 9.3472e-02, -6.3765e-02, 3.085e-02, -1.0355e-02, 2.2913e-03, -3.1575e-04, 2.4464e-05, -8.1266e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-5.9602, -4.0485e-03, 1.3198e-02, -1.0005e-02, 4.1426e-03, -1.0777e-03, 1.8747e-04, -2.1499e-05, 1.4512e-06, -4.2766e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-14.458, 3.205e-02, -1.042e-02, 7.3882e-03, -4.7955e-03, 1.7242e-03, -3.4265e-04, 3.7943e-05, -2.1987e-06, 5.2148e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782690B2/table-13")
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
