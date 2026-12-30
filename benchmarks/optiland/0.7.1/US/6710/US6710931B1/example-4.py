"""Zoom lens, 10 elements, 28.9 to 86.89 mm, f/3.98 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19, d20
    1: (35.7, 1.68, 15.37, 0.0, 38.90049),
    2: (13.01, 8.12, 8.93, 12.75, 38.9176),
    3: (0.99, 14.99, 2.05, 36.95, 38.93743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.94921e-05, 1.603327e-08, 3.08711e-10, -2.21116e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (43.859, 1.8, 1.622992),  # 1
        (18.85, 8.98, None),
        (-81.993, 1.6, 1.603112),
        (55.71, 0.15, None),
        (29.393, 2.55, 1.84666),  # 5
        (47.573, d6, None),
        (56.647, 2.08, 1.701536),
        (-190.859, 0.1, None),
        (27.9, 1.0, 1.84666),
        (15.524, 4.72, 1.603112),  # 10
        (-129.021, d11, None),
        (INF, 1.74, None),
        (-81.635, 0.8, 1.6727),
        (14.073, 2.61, 1.805181),
        (48.771, d15, None),  # 15
        (-139.337, 1.0, 1.58306),
        (264.589, 0.66, None),
        (-163.311, 2.45, 1.51633),
        (-27.55, d19, None),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-4")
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
