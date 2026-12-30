"""Miniature camera lens, 4 elements, 1.09 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-20.867, 1.2474, -30.047, 256.52, -5375.2, 42924.0, -192620.0, 406480.0),
    3: (3.0678, -3.3947, 31.269, -746.39, 8521.5, -49525.0, 109940.0, 45272.0),
    4: (-0.62845, -3.2572, 104.86, -1224.2, 9844.2, -45994.0, 94407.0, -23993.0),
    5: (0.15157, -4.2147, 89.127, -907.2, 5538.2, -19168.0, 27384.0, -653.99),
    6: (84.833, 2.1286, -11.597, 105.08, -2906.2, 30133.0, -139520.0, 251490.0),
    7: (-8.6378, 4.1029, -62.885, 586.19, -3203.4, 8182.1, -1839.7, -14922.0),
    8: (-10.091, -0.22307, -60.676, 601.82, -3064.1, 7404.2, -6627.4, 101.99),
    9: (-4.5639, -3.4773, 11.929, -29.418, 21.152, 46.899, -77.023, -8.9583),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.012, None),  # 1
    (1.002, 0.285, 1.54),
    (-0.916, 0.12, None),
    (-0.33, 0.16, 1.64),
    (-0.564, 0.02, None),  # 5
    (-4.014, 0.198, 1.54),
    (-0.519, 0.02, None),
    (0.627, 0.149, 1.64),
    (0.351, 0.349, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.118, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333843B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
