"""Zoom lens, 12 elements, 28.977 to 135.255 mm, f/4.75 to 7.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 17.369, 6.776, 41.286547),
    2: (14.473, 8.602, 3.232, 57.26801),
    3: (26.496, 0.752, 0.982, 71.18029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -4.5761e-05, -9.7111e-08, -4.845e-12, 1.7769e-13),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (107.238, 2.7, 1.80518),  # 1
        (45.584, 7.0, 1.48749),
        (-375.873, 0.2, None),
        (38.916, 4.8, 1.65844),
        (179.245, d5, None),  # 5
        (384.333, 1.6, 1.7725),
        (14.647, 4.3, None),
        (-85.111, 1.55, 1.72916),
        (25.952, 0.15, None),
        (21.031, 3.45, 1.84666),  # 10
        (-390.555, 0.9, None),
        (-41.249, 1.3, 1.7725),
        (-1572.096, d13, None),
        (INF, 1.0, None),
        (22.662, 2.8, 1.48749),  # 15
        (-68.646, 0.2, None),
        (32.666, 2.8, 1.48749),
        (-1735.26, 0.8, None),
        (-28.112, 1.54, 1.80809),
        (-83.49, d20, None),  # 20
        (35.586, 5.0, 1.51633),
        (-29.673, 4.045, None),
        (-103.663, 1.7, 1.7859),
        (60.309, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
