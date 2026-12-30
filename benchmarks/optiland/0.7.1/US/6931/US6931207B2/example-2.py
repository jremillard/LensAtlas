"""Zoom lens, 14 elements, 1 to 4.69 mm, f/2.47 to 3.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (0.13, 2.69, 0.43, 0.8535934),
    2: (1.42, 1.52, 1.3, 0.7744686),
    3: (3.4, 0.35, 2.33, 0.714206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (10.6605, -0.0090439, -0.0233522, 0.0208204, -0.027031),
    15: (-0.460017, -0.00696826, 0.00714048, -0.012914, 0.0139686),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (7.891, 0.24, 1.84666),  # 1
        (4.867, 0.81, 1.48749),
        (63.56, 0.03, None),
        (5.039, 0.53, 1.696797),
        (18.362, d5, None),  # 5
        (6.932, 0.15, 1.772499),
        (1.319, 0.6, None),
        (-6.059, 0.12, 1.743997),
        (2.47, 0.27, None),
        (3.727, 0.4, 1.84666),  # 10
        (-6.832, 0.09, None),
        (-2.684, 0.11, 1.48749),
        (-13.218, d13, None),
        (INF, 0.11, None),
        (1.369, 0.54, 1.8061),  # 15
        (-5.163, 0.32, 1.701536),
        (1.247, 0.19, None),
        (12.634, 0.11, 1.84666),
        (1.113, 0.54, 1.701536),
        (-4.872, 0.51, None),  # 20
        (2.516, 0.47, 1.43875),
        (-5.733, d22, None),
        (3.02, 0.43, 1.696797),
        (-8.912, 0.12, 1.84666),
        (17.38, 0.27, None),  # 25
        (INF, 0.4, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-2")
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
