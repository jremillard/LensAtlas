"""Miniature camera lens, 4 elements, 4.86 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.01072644, 0.01838989, -0.01120705, 0.00185685, -0.00242617, -0.00046308, -0.00034961),
    2: (-1305.96793, -0.06279411, -0.01763769, 0.01544627, -0.00409325, -0.00059032, 0.0),
    3: (3.03239511, -0.06908079, 0.01037376, -0.03496048, 0.05621924, -0.02629639, 0.00412339),
    4: (-0.35011579, 0.00205137, 0.00550642, -0.00917968, 0.00604146, 0.00723858, -0.00346392),
    5: (12.18532886, 0.06123213, -0.01934789, 0.01421314, -0.0057662, 0.00031621, 0.00023828),
    6: (-5.21074495, -0.02290518, 0.01943752, 0.00171549, -0.00140683, -2.655e-05, 2.786e-05),
    7: (81.83620738, -0.07469087, 0.00777992, 0.00416899, -0.00154534, 0.00019355, -6.48e-06),
    8: (-7.1805299, -0.05132788, 0.01330203, -0.00322747, 0.00041323, -2.165e-05, -6.8e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.12423, 0.93458, 1.5199),  # 1
    (37.39501, 0.16594, None),
    (5.88465, 0.50792, 1.6379),
    (3.05524, 0.83653, None),
    (-5.55943, 0.80042, 1.54413),  # 5
    (-1.48018, 0.08598, None),
    (21.83976, 0.80006, 1.53438),
    (1.55264, 1.1342, None),
    (INF, 0.15, 1.45844),
    (INF, 0.3, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9207365B2/example-7")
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
