"""Zoom lens, 8 elements, 5.06 to 24.27 mm, f/3.4 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.67, 12.77, 2.83, 2.62),
    2: (4.54, 4.58, 8.28, 3.08),
    3: (15.84, 1.31, 8.63, 2.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.39994e-05, 4.3111e-08, -9.73594e-10, 5.44916e-12),
    5: (0.005, 0.000378537, -5.56165e-06, 2.61919e-08, 2.68069e-10),
    6: (-0.124, -0.000224793, 1.51367e-05, -1.22207e-06, 1.37423e-08),
    10: (-0.078, -0.000399703, 3.77334e-05, 3.98996e-06, 7.399e-07),
    11: (0.0, 0.0017395, 8.20306e-05, 9.91441e-06, 1.46222e-06),
    15: (0.0, -6.90526e-05, 2.21932e-05, -9.10533e-07, 1.48759e-08),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (94.096, 0.8, 2.0017),  # 1
        (36.64, 0.1, None),
        (23.265, 2.68, 1.76802),
        (-65.988, d4, None),
        (-20.758, 0.87, 1.883),  # 5
        (5.946, 2.0, None),
        (13.375, 1.88, 2.10227),
        (42.0, d8, None),
        (INF, 0.1, None),
        (4.646, 2.61, 1.58913),  # 10
        (-14.474, 0.1, None),
        (6.683, 1.31, 1.6779),
        (34.534, 0.8, 2.00069),
        (3.633, d14, None),
        (14.262, 2.07, 1.7433),  # 15
        (-68.293, d16, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477455B2/example-3")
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
