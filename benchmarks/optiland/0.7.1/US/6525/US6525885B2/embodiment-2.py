"""Zoom lens, 13 elements, 7.51 to 21.23 mm, f/2.68 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (1.4, 12.3, 5.819, 5.011, 6.285651),
    2: (7.0, 6.7, 3.245, 7.585, 6.264592),
    3: (12.6, 1.1, 1.42, 9.41, 6.245571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000107973, -1.95022e-06, 3.30936e-08, -2.82138e-10),
    13: (-5.84434, 0.000131144, 6.14724e-07, -1.68267e-07, 4.04411e-09),
    21: (11.53148, 0.000163303, -3.95256e-06, 1.19208e-07, -1.84451e-09),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (65.17, 1.4, 1.84666),  # 1
        (29.478, 2.74, 1.7725),
        (127.5, 0.1, None),
        (22.349, 2.44, 1.7725),
        (56.773, d5, None),  # 5
        (1000.0, 0.04, 1.50703),
        (151.049, 0.96, 1.8061),
        (6.787, 2.91, None),
        (-15.102, 1.32, 1.60311),
        (9.19, 3.78, 1.834),  # 10
        (-26.3, d11, None),
        (INF, d12, None),
        (13.381, 0.04, 1.50703),
        (14.483, 4.96, 1.58913),
        (-20.252, 0.1, None),  # 15
        (11.816, 3.24, 1.7725),
        (-53.71, 0.8, 1.80518),
        (7.3, d18, None),
        (14.0, 3.18, 1.58913),
        (-66.205, 0.04, 1.50703),  # 20
        (-49.895, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6525885B2/embodiment-2")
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
