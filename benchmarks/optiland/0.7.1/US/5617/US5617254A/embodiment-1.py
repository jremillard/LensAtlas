"""Zoom lens, 6 elements, 35.959 to 67.896 mm, f/4.5 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.773, 11.51341),
    2: (5.418, 25.2561),
    3: (2.274, 43.98924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.84283, -0.000103991, 7.35304e-08, -4.49879e-08, 1.1155e-09),
    10: (4.13513, 8.64254e-05, 5.31203e-07, 5.0822e-09, 7.46982e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (11.331, 1.83, 1.53172),  # 1
        (18.864, 1.36, None),
        (-12.838, 1.0, 1.8061),
        (-115.806, 0.47, None),
        (-45.131, 2.17, 1.51823),  # 5
        (-15.633, 0.1, None),
        (44.616, 2.4, 1.5168),
        (-13.5, 0.5, None),
        (INF, d9, None),
        (-23.332, 1.88, 1.80518),  # 10
        (-18.102, 4.52, None),
        (-9.847, 1.5, 1.7433),
        (-36.272, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5617254A/embodiment-1")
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
