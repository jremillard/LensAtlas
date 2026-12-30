"""Projection zoom lens with an image inside, 20 elements, 8.78 to 8.61 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.43  # no value depends on it

POSITIONS = {  # d13, d15, d19, d21
    1: (4.066, 42.64, 24.408, 13.138),
    2: (5.056, 42.627, 22.413, 14.157),
    3: (3.0, 42.657, 26.554, 12.041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.35316, 1.5608e-05, -1.47629e-08, 1.94549e-11, -1.10889e-14),
    4: (-0.56964, -3.78549e-05, 1.28206e-07, -4.04978e-10, 9.8139e-14),
    14: (-0.647274, -7.70088e-07, 4.08756e-11, -1.17367e-13, 1.03873e-17),
    16: (0.0, -1.10339e-05, -8.30913e-09, 6.63707e-11, -9.81702e-14),
    17: (-0.603705, -6.77841e-05, 1.01013e-07, -1.50394e-10, 4.63185e-14),
    19: (-0.12251, 9.43487e-07, -2.43617e-11, 3.95374e-13, 6.34969e-16),
}  # fmt: skip


def rows(d13, d15, d19, d21):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (67.4794, 4.0, 1.51633),  # 1
        (32.1594, 6.3094, None),
        (63.7994, 3.5, 1.58313),
        (14.416, 23.5755, None),
        (-18.5478, 1.5, 1.84666),  # 5
        (113.1304, 6.0, 1.618),
        (-16.0612, 0.5, None),
        (114.3355, 6.0, 1.618),
        (-18.7162, 1.2, 1.84666),
        (81.0482, 6.0, 1.618),  # 10
        (-28.8496, 30.0617, None),
        (125.5471, 8.4, 1.80809),
        (-161.646, d13, None),
        (44.5676, 11.5, 1.90366),
        (303.8072, d15, None),  # 15
        (1057.1817, 2.3, 1.58313),
        (16.2945, 30.1193, None),
        (-1616.0801, 7.2, 1.83481),
        (-46.532, d19, None),
        (48.8448, 4.7, 1.53775),  # 20
        (388.9582, d21, None),
        (1357.8956, 1.2, 1.59349),
        (23.1051, 5.3, 1.84666),
        (176.0875, 6.3365, None),
        (INF, 9.286, None),  # 25
        (-68.8551, 1.5, 1.84666),
        (20.6708, 7.5, 1.48749),
        (-20.3262, 3.2565, None),
        (-16.2733, 1.5, 1.90366),
        (702.5298, 6.2, 1.51633),  # 30
        (-24.5996, 0.5, None),
        (-1479.2158, 9.9416, 1.43875),
        (-23.8476, 2.5, None),
        (64.3242, 5.8613, 1.7432),
        (-335.0048, 7.0, None),  # 35
        (INF, 38.7, 1.51633),
        (INF, 19.5, 1.84139),
        (INF, 8.0041, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11347026B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
