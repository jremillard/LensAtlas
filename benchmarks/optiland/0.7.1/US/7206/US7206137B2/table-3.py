"""Zoom lens, 17 elements, 6 to 105 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d21, d25
    1: (1.0, 40.107, 2.694, 1.482),
    2: (18.762, 13.774, 2.883, 9.864),
    3: (30.324, 1.3, 11.06, 2.599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 4.8037046e-05, -1.2998324e-09, -3.2660067e-09, 3.672688e-11, -5.9543386e-14),
    14: (0.0, -4.4372786e-05, -2.0247616e-07, 4.3913988e-09, -6.0699374e-10, 1.5490022e-11),
    20: (0.0, -0.00036655741, 2.5220861e-05, 1.7418822e-07, -2.912675e-09, 0.0),
    21: (0.0, -0.00024718709, 2.0036043e-05, -1.1982312e-07, 0.0, 0.0),
    26: (0.0, 0.00040122081, 5.3569246e-06, -3.1021429e-07, -2.0511969e-08, 0.0),
    27: (0.0, 0.00067276552, 1.6243678e-05, -1.2561839e-06, -6.7194647e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (59.712, 2.0, 1.84666),  # 1
        (35.515, 0.01, 1.514),
        (35.515, 5.135, 1.497),
        (-351.24, 0.1, None),
        (33.93, 3.66, 1.72916),  # 5
        (106.693, d6, None),
        (190.681, 1.1, 1.7725),
        (10.025, 6.192, None),
        (-9.809, 1.0, 1.497),
        (32.768, 0.01, 1.514),  # 10
        (32.768, 2.481, 1.84666),
        (-66.763, d12, None),
        (INF, 1.8, None),
        (10.923, 3.635, 1.58913),
        (-28.036, 0.01, 1.514),  # 15
        (-28.036, 2.4, 1.8061),
        (45.9, 1.0, None),
        (19.625, 2.5, 1.497),
        (-57.497, 8.334, None),
        (-6.587, 1.2, 1.53048),  # 20
        (-13.059, d21, None),
        (20.706, 3.076, 1.48749),
        (-12.08, 0.01, 1.514),
        (-12.08, 2.006, 1.80518),
        (-19.021, d25, None),  # 25
        (-25.419, 1.56, 1.53048),
        (-18.182, 1.0, None),
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206137B2/table-3")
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
