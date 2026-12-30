"""Zoom lens, 18 elements, 18.594 to 193.984 mm, f/3.61 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31, d33
    1: (2.398, 24.235, 7.722, 34.411, 2.09212),
    2: (30.162, 10.248, 2.826, 60.575, 2.07128),
    3: (54.412, 1.0, 1.6, 75.309, 2.06178),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.37306e-05, -6.70281e-08, 2.53625e-10, -3.77265e-13),
    16: (-1.0, 2.94368e-06, -1.10467e-07, 1.96479e-09, -1.07803e-11),
    22: (-1.0, -1.67855e-05, 6.46721e-08, -7.49482e-10, 2.94548e-12),
}  # fmt: skip


def rows(d5, d14, d21, d31, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (111.743, 1.3, 1.84666),  # 1
        (65.15, 7.34, 1.497),
        (-1083.31, 0.1, None),
        (58.682, 5.44, 1.72916),
        (171.718, d5, None),  # 5
        (269.978, 0.02, 1.5361),
        (95.628, 1.0, 1.835),
        (14.081, 6.21, None),
        (-29.358, 1.0, 1.8042),
        (41.488, 0.1, None),  # 10
        (31.601, 5.07, 1.84666),
        (-31.601, 2.86, None),
        (-18.208, 1.0, 1.7725),
        (-41.239, d14, None),
        (INF, 0.6, None),  # 15
        (46.135, 0.16, 1.5361),
        (56.324, 3.37, 1.43875),
        (-42.91, 0.1, None),
        (21.523, 5.32, 1.51742),
        (-27.127, 1.0, 1.834),  # 20
        (48.546, d21, None),
        (26.135, 0.02, 1.5361),
        (27.872, 4.34, 1.56883),
        (-47.251, 0.1, None),
        (67.651, 2.93, 1.6131),  # 25
        (-85.508, 0.56, None),
        (-884.005, 1.0, 1.834),
        (18.397, 1.78, None),
        (82.03, 4.94, 1.60562),
        (-17.056, 1.0, 1.834),  # 30
        (-39.619, d31, None),
        (4.0, 1.5168, None),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7457049B2/table-19")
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
