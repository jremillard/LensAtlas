"""Zoom lens, 16 elements, 29 to 101.44 mm, f/4.16 to 5.26. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d17, d23, d29
    1: (2.28, 13.91, 0.8, 9.13, 38.124621),
    2: (12.25, 7.96, 4.16, 5.77, 47.613595),
    3: (28.44, 1.34, 6.49, 3.43, 51.546598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 1.45326e-06, -1.66852e-08, 2.67704e-10, -1.39088e-12),
}  # fmt: skip


def rows(d5, d13, d17, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (108.591, 1.5, 1.84666),  # 1
        (54.43, 7.79, 1.622992),
        (1851.906, 0.2, None),
        (41.822, 6.07, 1.712995),
        (115.785, d5, None),  # 5
        (92.731, 1.2, 1.834),
        (12.487, 4.75, None),
        (-35.612, 1.1, 1.804),
        (33.983, 0.2, None),
        (24.005, 4.55, 1.84666),  # 10
        (-41.539, 0.5, None),
        (-24.641, 1.0, 1.772499),
        (-67.354, d13, None),
        (INF, 0.39, None),
        (27.872, 1.0, 1.84666),  # 15
        (14.768, 5.3, 1.603112),
        (-35.206, d17, None),
        (22.069, 3.27, 1.517417),
        (-24.545, 1.0, 1.834807),
        (4016.395, 1.8, None),  # 20
        (-62.727, 2.82, 1.84666),
        (-14.382, 1.0, 1.72342),
        (44.669, d23, None),
        (-6743.672, 3.83, 1.583126),
        (-26.332, 0.15, None),  # 25
        (60.361, 5.25, 1.517417),
        (-25.811, 1.72, None),
        (-19.913, 1.4, 1.805181),
        (-134.908, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788464B2/example-1")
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
