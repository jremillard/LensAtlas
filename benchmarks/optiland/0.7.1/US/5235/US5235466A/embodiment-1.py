"""Zoom lens, 10 elements, 6.141 to 60.41 mm, f/1.66 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d21
    1: (1.0, 20.353, 8.217, 2.0, 0.777266),
    2: (14.42, 6.933, 3.528, 6.689, 0.778512),
    3: (18.699, 2.654, 8.217, 2.0, 0.780878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.182753, -7.71224e-07, -4.53823e-07, -7.59748e-09, -1.10345e-09, -3.11441e-12, 2.89657e-13),
    12: (25.0365, 4.37245e-05, -6.89727e-07, -5.99825e-09, -9.23199e-10, -1.51937e-11, 4.96766e-13),
    15: (-41.0808, 4.56805e-05, 2.86433e-07, -1.76905e-08, -1.578e-10, -1.61784e-11, 4.47078e-13),
    16: (-3.944, 0.000120599, 2.14525e-06, -1.15852e-09, -8.00072e-10, 5.30929e-12, 1.27422e-13),
}  # fmt: skip


def rows(d5, d10, d12, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (39.204, 1.0, 1.80518),  # 1
        (21.203, 6.6, 1.58913),
        (-80.781, 0.15, None),
        (18.777, 2.2, 1.60311),
        (31.043, d5, None),  # 5
        (31.043, 0.7, 1.7725),
        (7.732, 2.8, None),
        (-9.331, 0.7, 1.7725),
        (7.829, 2.8, 1.84666),
        (-641.47, d10, None),  # 10
        (18.662, 3.0, 1.60602),
        (-63.686, d12, None),
        (-15.127, 0.7, 1.80518),
        (-348.242, 0.15, None),
        (47.924, 2.4, 1.51565),  # 15
        (-18.252, 0.15, None),
        (38.878, 3.6, 1.48749),
        (-11.603, d18, None),
        (INF, 20.0, 1.58913),
        (INF, 3.4, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5235466A/embodiment-1")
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
