"""Zoom lens, 9 elements, 6.1 to 17.993 mm, f/3.06 to 3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d10, d11, d14, d17, d21
    1: (13.91, 0.46, 1.34, 6.23, 5.33, 1.36),
    2: (3.96, 12.72, 2.96, 4.96, 2.26, 1.36),
    3: (0.51, 14.27, 8.18, 3.09, 1.09, 1.36),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 1.59251e-05, 4.32015e-07),
    8: (0.0, -3.16339e-05, -1.13143e-07),
    15: (0.0, -0.000725293, -2.99773e-05),
    17: (0.0, -0.000143049, -5.80127e-06),
}  # fmt: skip


def rows(d7, d10, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (21.073, 0.9, 1.74738),  # 1
        (9.328, 3.67, None),
        (INF, 10.0, 1.88),
        (INF, 0.72, None),
        (-55.494, 2.2, 1.8061),  # 5
        (-11.72, 5.54, 1.51633),
        (30.291, d7, None),
        (16.684, 6.34, 1.69397),
        (-12.0, 0.9, 1.84465),
        (-25.607, d10, None),  # 10
        (INF, d11, None),
        (-19.599, 0.9, 1.52152),
        (6.828, 1.49, 1.81464),
        (17.305, d14, None),
        (25.754, 5.67, 1.56907),  # 15
        (-6.2, 0.35, 1.65228),
        (-8.121, d17, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7848030B2/embodiment-14")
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
