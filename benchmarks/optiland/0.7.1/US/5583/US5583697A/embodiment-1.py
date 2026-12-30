"""Zoom lens, 11 elements, 1 to 12.02 mm, f/1.85 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d24
    1: (0.18, 4.04, 1.8, 0.4078228),
    2: (2.56, 1.66, 0.77, 1.434999),
    3: (3.97, 0.26, 1.54, 0.64846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.6807, -0.020709, -0.0016438, -0.00050373, 0.0002223),
}  # fmt: skip


def rows(d5, d11, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (9.3897, 0.2554, 1.84666),  # 1
        (4.9463, 1.1395, 1.60311),
        (-41.5252, 0.0393, None),
        (4.0366, 0.5697, 1.6968),
        (9.6212, d5, None),  # 5
        (6.6736, 0.1179, 1.883),
        (1.2243, 0.5206, None),
        (-2.1809, 0.1179, 1.713),
        (2.1809, 0.1965, None),
        (2.7665, 0.334, 1.84666),  # 10
        (-19.2755, d11, None),
        (INF, 0.22, None),
        (3.4259, 0.5697, 1.58313),
        (-7.2054, 0.0295, None),
        (2.2478, 0.5501, 1.63854),  # 15
        (-18.232, 0.1091, None),
        (5.8076, 0.1375, 1.80518),
        (1.5742, d18, None),
        (1.7973, 0.1375, 1.84666),
        (1.4, 0.0393, None),  # 20
        (1.638, 0.5108, 1.51633),
        (-7.518, 0.5894, None),
        (INF, 0.9823, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583697A/embodiment-1")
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
