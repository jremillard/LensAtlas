"""Zoom lens, 7 elements, 4.5 to 13.5 mm, f/2.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d12, d14, d20
    1: (13.21458, 1.99998, 0.66093, 0.5203396),
    2: (6.00621, 5.88825, 0.43631, 0.4972991),
    3: (1.51417, 11.91608, 0.48, 0.5150424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00048156, -5.8117e-06, 3.8921e-07, 2.1239e-08),
    14: (0.0, 0.001327, -6.0317e-05, 3.8903e-06, -8.4104e-08),
}  # fmt: skip


def rows(d6, d12, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (13.8543, 1.0, 1.79952),  # 1
        (6.1958, 3.4996, None),
        (-171.9549, 0.9, 1.7725),
        (16.0002, 0.2, None),
        (8.3659, 2.1, 1.84666),  # 5
        (14.3488, d6, None),
        (INF, 1.0, None),
        (13.2553, 2.4895, 1.58913),
        (-11.7815, 0.3, None),
        (3.9752, 2.0, 1.72916),  # 10
        (8.1724, 0.5, 1.80518),
        (2.7681, d12, None),
        (-33.8473, 2.6465, 1.58913),
        (-6.2193, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.0, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 1.2, None),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515804B2/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
