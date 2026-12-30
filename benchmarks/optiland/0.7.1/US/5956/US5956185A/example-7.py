"""Zoom lens, 11 elements, 29.005 to 58.21 mm, f/2.9 to 5.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (1.0924, 9.4057, 5.999),
    2: (7.2598, 1.1853, 34.711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (192.4417395, 0.0001405736527, 5.934741859e-07, 2.529970914e-09, 2.221682217e-11),
    18: (-24.04648559, -4.05395384e-06, -3.404100952e-08, 2.900082058e-10, -1.968864011e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-18.208, 1.59, 1.80518),  # 1
        (-26.649, 0.1, None),
        (-78.298, 2.2, 1.497),
        (-19.381, d4, None),
        (INF, 2.64, None),  # 5
        (-21.393, 0.8, 1.6228),
        (8.172, 3.92, 1.81474),
        (-155.362, 0.73, None),
        (-30.231, 1.67, 1.72342),
        (71.756, 0.11, None),  # 10
        (52.15, 2.28, 1.618),
        (-17.33, 0.12, None),
        (-85.509, 5.23, 1.497),
        (-8.449, 1.2, 1.84666),
        (-12.157, d15, None),  # 15
        (-45.641, 1.85, 1.84666),
        (-26.07, 0.12, None),
        (-153.453, 1.2, 1.62299),
        (34.213, 6.59, None),
        (-15.305, 1.2, 1.6968),  # 20
        (-61.071, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
