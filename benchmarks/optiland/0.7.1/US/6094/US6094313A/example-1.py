"""Zoom lens, 12 elements, 36.5497 to 200.15 mm, f/4.38 to 9.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d20, d24
    1: (1.28716, 2.60928, 20.94514, 7.289291),
    2: (3.25, 2.60928, 19.91214, 8.538396),
    3: (17.22, 2.37114, 8.40527, 36.89058),
    4: (21.6582, 2.019, 2.15425, 93.47946),
    5: (21.79915, 1.79018, 1.45, 109.6129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 3.23999e-05, 2.67357e-08, -1.05591e-09, 9.00554e-12),
    18: (0.0, 2.89739e-07, 4.97211e-08, -9.52729e-10, 5.48039e-12),
    23: (0.0, 2.5779e-05, 7.8006e-08, -1.5033e-10, 1.7915e-12),
}  # fmt: skip


def rows(d6, d12, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-62.78365, 1.45, 1.834),  # 1
        (-2512.44773, 0.1, None),
        (74.00764, 3.15, 1.48749),
        (-93.66424, 0.1, None),
        (33.77924, 4.2, 1.497),  # 5
        (-1254.98741, d6, None),
        (-40.42074, 1.2, 1.7725),
        (16.42014, 1.05, None),
        (30.53437, 2.65, 1.84666),
        (-31.61984, 0.77, None),  # 10
        (-19.24809, 1.15, 1.61772),
        (-25.76696, d12, None),
        (INF, 0.75, None),
        (125.88236, 3.45, 1.57099),
        (-16.49758, 0.1, None),  # 15
        (-25.07421, 1.2, 1.80518),
        (20.92933, 8.15, 1.56384),
        (-48.64432, 1.534, None),
        (-57.11111, 2.65, 1.72916),
        (-18.5163, d20, None),  # 20
        (-45.46824, 3.6, 1.84666),
        (-19.79729, 1.128, None),
        (-15.44019, 1.6, 1.7725),
        (57.74058, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094313A/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
