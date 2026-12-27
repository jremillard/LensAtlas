"""US11579412B2/embodiment-3: miniature camera lens, 8 elements, 9.22 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.22 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.953, None),  # 1: stop
    (3.099, 1.021, (1.545, 56.1)),
    (9.755, 0.04, None),
    (8.883, 0.34, (1.669, 19.5)),
    (4.794, 0.71, None),  # 5
    (INF, -0.353, None),
    (5.191, 0.44, (1.544, 56)),
    (6.998, 0.372, None),
    (INF, 0.366, None),
    (61.843, 0.418, (1.669, 19.5)),  # 10
    (25.325, 0.109, None),
    (-159.622, 0.429, (1.544, 56)),
    (-15.17, 0.97, None),
    (-15.795, 0.47, (1.639, 23.5)),
    (9961.205, 0.228, None),  # 15
    (4.223, 0.696, (1.584, 28.2)),
    (9.246, -1.188, None),
    (INF, 2.891, None),
    (-5.906, 0.72, (1.534, 55.9)),
    (13.793, 0.5, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.13284, 6.1051e-04, 2.1216e-04, -2.0701e-04, 1.1297e-04, -3.5139e-05, 5.3866e-06, -3.4313e-07, 0.0, 0.0),
    3: (-43.09, 8.9546e-03, -3.76e-03, 7.7532e-04, 4.6691e-05, -4.1132e-05, 5.5584e-06, -2.5745e-07, 0.0, 0.0),
    4: (-3.9469, 4.759e-03, -1.2099e-03, 3.0634e-04, 8.3915e-05, -2.1726e-05, -2.0597e-07, 2.1143e-07, 0.0, 0.0),
    5: (0.0039851, 9.8948e-04, 2.291e-03, -4.4951e-04, 1.6498e-04, -1.8506e-05, 1.9411e-06, -4.5331e-07, 0.0, 0.0),
    7: (-12.895, 4.2904e-03, -8.0094e-04, 5.0803e-04, -1.1788e-04, 8.4528e-05, -4.1139e-05, 1.4595e-05, -2.8161e-06, 2.208e-07),
    8: (-1.0795, -5.276e-03, 1.5579e-04, 1.3132e-03, -1.6913e-03, 1.3413e-03, -6.2385e-04, 1.7354e-04, -2.6502e-05, 1.722e-06),
    10: (-90.0, -1.4553e-02, 2.8718e-03, -4.6939e-03, 3.5416e-03, -1.7959e-03, 5.8491e-04, -1.1855e-04, 1.3603e-05, -6.8977e-07),
    11: (-90.0, -1.6765e-02, 2.6421e-03, -3.2677e-03, 1.9332e-03, -7.3705e-04, 1.7356e-04, -2.2559e-05, 1.2134e-06, 0.0),
    12: (-76.554, -1.5069e-02, 5.25e-04, -1.6777e-03, 1.7991e-03, -9.1455e-04, 2.7921e-04, -4.9967e-05, 4.8186e-06, -1.9487e-07),
    13: (-8.3044, -8.8415e-03, -3.6469e-03, 2.6565e-03, -1.3262e-03, 5.1925e-04, -1.364e-04, 2.2178e-05, -1.9663e-06, 7.1302e-08),
    14: (-2.9832, 5.6602e-03, -4.7773e-03, 1.137e-03, -1.5537e-04, -1.5457e-05, 8.4655e-06, -1.2641e-06, 8.8414e-08, -2.3687e-09),
    15: (90.0, -1.586e-02, 1.1579e-03, 2.9957e-04, -1.1525e-04, 1.1118e-05, -1.8652e-07, -1.8462e-08, 5.9534e-10, 0.0),
    16: (-12.278, -9.7661e-03, -4.8588e-03, 1.4214e-03, -2.3288e-04, 3.2465e-05, -4.8191e-06, 5.124e-07, -2.8072e-08, 5.9185e-10),
    17: (1.488, -1.1257e-03, -5.8625e-03, 1.5052e-03, -2.0931e-04, 1.7253e-05, -8.277e-07, 2.1293e-08, -2.2677e-10, -1.635e-14),
    19: (-0.72467, -1.0336e-02, 1.4636e-03, -8.4186e-05, 2.3318e-06, 7.3009e-09, -2.902e-09, 9.8591e-11, -1.4993e-12, 8.9789e-15),
    20: (-90.0, -9.8444e-03, 9.4188e-04, -5.0907e-05, 4.6621e-07, 1.1776e-07, -7.929e-09, 2.3754e-10, -3.5144e-12, 2.0672e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579412B2/embodiment-3")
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
