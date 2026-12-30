"""Zoom lens, 8 elements, 5 to 14.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (14.64, 4.83, 3.55, 0.918092),
    2: (5.46, 13.24, 3.02, 0.924306),
    3: (2.12, 21.64, 2.51, 0.910392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.242523, -0.000597797, -1.56333e-06, -7.09941e-07, 2.27735e-08, -6.39051e-10),
    8: (-0.127422, -0.000312555, -9.46539e-06, 8.23854e-08, -3.89693e-08, 0.0),
    14: (0.0, -0.000172597, 7.00489e-06, -1.67824e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.735, 1.3, 1.6747),  # 1
        (6.518, 2.02, None),
        (21.785, 0.8, 1.7725),
        (8.687, 1.48, None),
        (11.006, 2.0, 1.84666),  # 5
        (33.156, d6, None),
        (INF, 0.8, None),
        (4.526, 2.2, 1.7433),
        (11.087, 0.6, 1.69895),
        (3.873, 0.75, None),  # 10
        (10.369, 0.5, 1.84666),
        (6.401, 1.8, 1.60311),
        (-19.975, d13, None),
        (12.11, 1.5, 1.48749),
        (-54.317, d15, None),  # 15
        (INF, 2.83, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822808B2/example-10")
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
