"""Zoom lens, 11 elements, 39.338 to 192.415 mm, f/4.79 to 13.9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d20
    1: (3.6, 15.43402, 6.02914),
    2: (12.44329, 7.47062, 31.28139),
    3: (20.17378, 2.41555, 83.65253),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.8485, 7.4293e-06, 1.2276e-07, -1.941e-11, -2.0467e-11),
    14: (-18.6612, 3.1184e-06, 5.1849e-07, 3.1155e-09, -7.6338e-12),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-40.0753, 1.5, 1.84666),  # 1
        (-59.5371, 0.15, None),
        (30.1811, 3.7, 1.497),
        (-117.0178, d4, None),
        (-22.3137, 1.45, 1.834),  # 5
        (13.4338, 3.25, 1.72825),
        (-108.7335, 0.15, None),
        (33.7625, 6.9858, 1.80809),
        (21.1104, 2.9, 1.51742),
        (-54.8767, 0.15, None),  # 10
        (39.6423, 2.45, 1.51633),
        (-21.4789, 0.5, None),
        (INF, d13, None),
        (-33.482, 0.15, 1.52288),
        (-56.6945, 1.45, 1.801),  # 15
        (80.5137, 0.29, None),
        (40.996, 3.1032, 1.80518),
        (-65.7107, 4.8609, None),
        (-12.0731, 1.68, 1.7725),
        (-84.4506, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-9")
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
