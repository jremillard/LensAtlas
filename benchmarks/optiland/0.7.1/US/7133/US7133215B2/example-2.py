"""Zoom lens, 6 elements, 1 to 2.826 mm, f/2.88 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (2.369, 1.225, 0.3, 0.196),
    2: (1.079, 2.051, 0.3, 0.196),
    3: (0.346, 3.378, 0.3, 0.196),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.987, 0.21279, -0.06147, 0.0, 0.0),
    6: (-0.3942, -0.0062924, 0.12817, -0.47535, 0.94302),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.3786, 0.134, 1.7725),  # 1
        (0.881, 0.449, None),
        (1.813, 0.17, 1.84666),
        (3.9849, d4, None),
        (INF, 0.013, None),  # 5
        (0.7917, 0.429, 1.8061),
        (1.799, 0.107, 1.92286),
        (0.6948, 0.077, None),
        (2.2859, 0.186, 1.72916),
        (-2.9293, d10, None),  # 10
        (2.0847, 0.229, 1.497),
        (87.2758, d12, None),
        (INF, 0.437, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133215B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
