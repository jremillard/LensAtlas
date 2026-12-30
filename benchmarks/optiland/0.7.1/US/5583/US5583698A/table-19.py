"""Zoom lens, 10 elements, 4.509 to 44.798 mm, f/1.653 to 2.215. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.7, 16.743, 5.145, 1.01, 2.061327),
    2: (11.75, 5.693, 1.834, 4.312, 2.059411),
    3: (14.791, 2.652, 4.207, 1.949, 2.061429),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.02513e-08, -2.72954e-09, 4.14093e-11, -1.97844e-13),
    11: (-2.50876, -0.000111214, -8.60063e-06, 1.47214e-08, -1.35784e-09),
    12: (0.0, -7.09184e-06, -1.08469e-05, 8.22637e-08, -2.21015e-09),
    15: (-3.03824, 2.1998e-05, 4.84147e-06, 4.88427e-08, -5.87663e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (27.44, 0.9, 1.80518),  # 1
        (16.601, 5.4, 1.58913),
        (-109.514, 0.2, None),
        (15.771, 2.3, 1.60311),
        (25.77, d5, None),  # 5
        (21.035, 0.6, 1.7725),
        (5.242, 2.8, None),
        (-6.759, 0.8, 1.66547),
        (7.356, 2.05, 1.84666),
        (INF, d10, None),  # 10
        (19.122, 1.98, 1.5145),
        (-39.494, d12, None),
        (-17.936, 0.6, 1.84666),
        (74.639, 2.21, 1.5145),
        (-11.866, 0.1, None),  # 15
        (21.274, 3.62, 1.48749),
        (-10.288, d17, None),
        (INF, 14.0, 1.58913),
        (INF, 3.9, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583698A/table-19")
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
