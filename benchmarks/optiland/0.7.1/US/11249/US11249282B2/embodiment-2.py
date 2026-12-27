"""US11249282B2/embodiment-2: miniature camera lens, 7 elements, 3.59 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.402, None),  # 1: stop
    (1.791, 0.56, (1.545, 56.1)),
    (4.247, 0.044, None),
    (3.454, 0.2, (1.632, 23.4)),
    (3.31, 0.174, None),  # 5
    (INF, 0.132, None),
    (18.896, 0.731, (1.544, 56)),
    (-2.787, 0.037, None),
    (-2.837, 0.22, (1.669, 19.4)),
    (INF, 0.137, None),  # 10
    (4.405, 0.3, (1.645, 22.5)),
    (2.275, 0.125, None),
    (2.138, 0.54, (1.582, 30.2)),
    (-2.344, 0.502, None),
    (-2.706, 0.383, (1.566, 37.4)),  # 15
    (2.163, 0.373, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55625, 6.0851e-02, -3.3161e-01, 1.3613e+00, -3.2044e+00, 4.6422e+00, -4.1526e+00, 2.2125e+00, -6.3121e-01, 7.0847e-02),
    3: (-33.815, -8.5108e-02, 1.0597e-01, 2.5208e-01, -1.1668e+00, 1.6183e+00, -4.9726e-01, -9.6634e-01, 9.9654e-01, -2.8382e-01),
    4: (-1.2751, -2.2703e-01, 4.7206e-01, -1.2184e+00, 2.9513e+00, -5.9051e+00, 8.4732e+00, -7.7051e+00, 3.8991e+00, -8.2822e-01),
    5: (-2.7521, -6.2802e-02, -1.1547e-01, 1.2497e+00, -5.2445e+00, 1.2474e+01, -1.7949e+01, 1.5546e+01, -7.4866e+00, 1.5546e+00),
    7: (-45.713, -6.7663e-02, 2.9391e-01, -2.1366e+00, 7.5895e+00, -1.6248e+01, 2.1055e+01, -1.6119e+01, 6.6443e+00, -1.1143e+00),
    8: (0.38466, 2.0211e-01, -1.4674e+00, 5.7585e+00, -1.4347e+01, 2.1598e+01, -1.9915e+01, 1.1063e+01, -3.4093e+00, 4.4861e-01),
    9: (2.6171, 2.17e-01, -1.2094e+00, 4.0683e+00, -9.0601e+00, 1.2332e+01, -1.0087e+01, 4.7741e+00, -1.1724e+00, 1.0957e-01),
    10: (0.0, 2.4829e-02, -9.4287e-02, -9.415e-02, 4.4943e-01, -6.8361e-01, 5.8342e-01, -2.9859e-01, 8.3682e-02, -9.4382e-03),
    11: (5.0036, -3.1395e-01, 8.7488e-01, -2.0655e+00, 3.3133e+00, -3.6394e+00, 2.6572e+00, -1.2214e+00, 3.1697e-01, -3.5146e-02),
    12: (-19.853, -3.647e-01, 6.6966e-01, -1.142e+00, 1.2893e+00, -9.6016e-01, 4.6732e-01, -1.405e-01, 2.3412e-02, -1.6463e-03),
    13: (-0.22422, -1.7517e-01, 2.2206e-01, -2.2141e-01, 6.1639e-02, 4.4616e-02, -5.0586e-02, 2.1231e-02, -4.2087e-03, 3.234e-04),
    14: (-35.117, -4.7683e-02, 3.2293e-01, -4.0119e-01, 2.4983e-01, -9.5746e-02, 2.3702e-02, -3.7041e-03, 3.31e-04, -1.2766e-05),
    15: (-0.16423, -6.9263e-02, -8.5072e-03, 1.7799e-03, 2.7302e-02, -1.9505e-02, 6.0034e-03, -9.6697e-04, 8.0118e-05, -2.704e-06),
    16: (-6.824, -1.2616e-01, 8.0992e-02, -4.7964e-02, 2.1847e-02, -7.0215e-03, 1.4764e-03, -1.8968e-04, 1.3347e-05, -3.8962e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-2")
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
