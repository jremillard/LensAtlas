"""Zoom lens, 10 elements, 5.06 to 14.27 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d10, d11, d19, d25
    1: (0.687, 9.432, 5.966, 1.013, 1.007715),
    2: (6.156, 3.963, 3.864, 3.114, 1.007216),
    3: (8.618, 1.5, 0.68, 6.298, 1.005936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00017761897, 1.6277411e-05, -5.2808932e-07, 1.0291052e-08),
    8: (0.0, -0.00086595067, -1.8819405e-06, -5.8863237e-07, -3.2014095e-09),
    18: (0.0, -0.00078287551, 0.00017275845, -4.4241975e-05, 3.5649848e-06),
    19: (0.0, 0.001246385, 0.00045758902, -8.5119081e-05, 6.4382229e-06),
    20: (0.0, 0.00083904492, -1.6809388e-05, 5.963177e-06, 0.0),
    21: (0.0, 0.0012586026, -9.5770492e-05, 1.0617913e-05, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (28.746, 0.8, 1.84666),  # 1
        (11.263, 2.5, None),
        (INF, 8.83, None),
        (INF, 0.31, None),
        (30.752, 2.106, 1.713),  # 5
        (-22.478, d6, None),
        (-14.107, 1.2, 1.522),
        (5.259, 1.288, None),
        (8.873, 1.29, 1.84666),
        (20.267, d10, None),  # 10
        (INF, d11, None),
        (9.5, 1.904, 1.7545),
        (-534.205, 0.1, None),
        (6.161, 4.853, 1.48749),
        (-9.351, 0.01, 1.514),  # 15
        (-9.351, 0.8, 1.84666),
        (4.704, 0.88, None),
        (5.109, 1.465, 1.522),
        (9.626, d19, None),
        (8.38, 1.448, 1.5251),  # 20
        (86.865, 0.9, None),
        (INF, 1.27, 1.5168),
        (INF, 0.6, None),
        (INF, 0.64, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248293B2/example-1")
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
