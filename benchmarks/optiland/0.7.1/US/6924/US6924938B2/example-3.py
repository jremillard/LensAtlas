"""Zoom lens, 12 elements, 7.404 to 71.82 mm, f/3.2 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19, d21, d25
    1: (0.532, 22.11, 12.6, 3.02, 2.407, 4.874114),
    2: (14.053, 8.569, 7.257, 5.514, 2.998, 7.160949),
    3: (21.478, 1.164, 1.0, 17.5, 1.7, 2.882208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.149, -1.2e-06, -1.92e-09, -1.76e-12, -4.48e-15),
    6: (326.153, 2.64e-05, -1.59e-07, 1.4e-09, -5.68e-12),
    13: (-2.285, 0.000104, -4.57e-07, -1.7e-08, 1.51e-12),
    15: (-0.902, -4.24e-05, 8.35e-08, 3.56e-09, -5.75e-11),
    20: (-0.226, -6.12e-07, -2.77e-07, 5.93e-08, -1.25e-09),
}  # fmt: skip


def rows(d5, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (89.755, 1.2, 1.783),  # 1
        (27.999, 4.458, 1.619),
        (227.885, 0.1, None),
        (26.06, 4.801, 1.617),
        (-11645.225, d5, None),  # 5
        (-279.679, 1.0, 1.832),
        (10.975, 3.231, None),
        (-61.442, 0.8, 1.541),
        (10.925, 3.597, 1.717),
        (-15.956, 0.8, 1.773),  # 10
        (42.21, d11, None),
        (INF, 1.0, None),
        (11.846, 1.284, 1.487),
        (20.211, d14, None),
        (13.91, 2.41, 1.5),  # 15
        (-25.091, 0.1, None),
        (13.689, 3.374, 1.691),
        (-18.625, 3.5, 1.787),
        (7.393, d19, None),
        (15.21, 1.622, 1.487),  # 20
        (-281.555, d21, None),
        (INF, 0.927, 1.549),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-3")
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
