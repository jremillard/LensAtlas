"""Wide-angle lens, 5 elements, 2.03 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.018509, -0.002345, -0.00045646, -9.9159e-06, 9.708e-06, 2.0726e-06, -3.5303e-07),
    2: (0.0, 0.038669, 0.0090798, 0.0044786, -0.0087981, -2.0173e-15, -6.2024e-17, -1.9349e-18),
    4: (0.0, -0.013291, 0.00048394, -0.006116, 0.0018879, -2.9145e-14, -5.9201e-16, -1.2255e-17),
    5: (0.0, -0.018485, -0.0054299, 0.0010664, -0.00071994, -2.9156e-14, -5.9201e-16, -1.2255e-17),
    6: (0.0, -0.0026105, 0.00016317, 3.6449e-05, -8.4081e-06, -2.9257e-14, -5.9293e-16, -1.2205e-17),
    7: (0.0, -0.0011898, -9.4546e-05, -8.179e-05, -1.1827e-05, -2.8675e-14, -5.9037e-16, -1.2283e-17),
    8: (0.0, 8.1072e-05, -0.00067499, 2.375e-05, 1.5372e-05, -1.2478e-07, -6.0865e-16, -1.2361e-17),
    9: (0.0, 0.0045229, 0.0019497, 0.0001848, 1.0784e-05, -2.9913e-14, -5.7895e-16, -1.2183e-17),
    10: (0.0, -0.012586, -0.0016313, -0.00013523, -4.0942e-05, -2.3649e-08, -5.8617e-16, -1.2377e-17),
    11: (0.0, 0.014921, -0.0052059, -0.00012672, 3.8428e-05, -5.372e-15, -8.1462e-17, -2.051e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.626, 0.5607, 1.53),  # 1
    (1.436, 0.9939, None),
    (INF, 0.2465, None),
    (18.7795, 1.0585, 1.53),
    (-3.3205, 0.0531, None),  # 5
    (6.0796, 0.7303, 1.53),
    (-17.0918, 1.0523, None),
    (-9.4753, 0.6792, 1.53),
    (-2.635, 0.05, None),
    (2.6414, 1.2568, 1.62),  # 10
    (4.0675, 0.543, None),
    (INF, 0.21, 1.52),
    (INF, 0.5656, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11226471B2/embodiment-4")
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
