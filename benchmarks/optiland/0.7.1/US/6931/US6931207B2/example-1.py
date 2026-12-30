"""Zoom lens, 14 elements, 1 to 6.81 mm, f/2.44 to 3.6. Optiland 0.7.1.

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
    1: (0.14, 3.08, 0.38, 1.110269),
    2: (1.99, 1.28, 1.52, 1.281317),
    3: (4.26, 0.35, 3.37, 0.7749603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (6.3482, -0.000381929, -0.0175966, 0.0132512, -0.0159689),
    11: (-0.636293, -0.000710089, -0.00266405, -0.00175694, -0.00186916),
    15: (-0.421759, -0.00889717, -0.00234403, 0.0133403, -0.0147831),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.527, 0.24, 1.84666),  # 1
        (5.713, 0.72, 1.603112),
        (76.147, 0.03, None),
        (5.157, 0.47, 1.603112),
        (15.192, d5, None),  # 5
        (6.49, 0.15, 1.772499),
        (1.281, 0.72, None),
        (-5.831, 0.12, 1.719995),
        (2.786, 0.12, None),
        (3.332, 0.43, 1.8331),  # 10
        (-4.317, 0.09, None),
        (-2.477, 0.11, 1.772499),
        (-9.143, d13, None),
        (INF, 0.11, None),
        (1.493, 0.54, 1.7433),  # 15
        (-13.935, 0.58, 1.647689),
        (1.282, 0.19, None),
        (9.211, 0.11, 1.84666),
        (1.768, 0.49, 1.701536),
        (-6.078, 0.49, None),  # 20
        (2.591, 0.43, 1.43387),
        (-7.077, d22, None),
        (3.491, 0.35, 1.804),
        (-13.483, 0.12, 1.761821),
        (14.406, 0.27, None),  # 25
        (INF, 0.32, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-1")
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
