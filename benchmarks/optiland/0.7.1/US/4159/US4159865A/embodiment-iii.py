"""Zoom lens, 11 elements, 1 to 1.501 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d23
    1: (0.8838, 1.52858),
    2: (0.498, 1.65762),
    3: (0.02, 1.892844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.025151, 0.002668, 6.3508e-05, 0.00042858),
}  # fmt: skip


def rows(d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (3.10519, 0.08333, 1.6393),  # 1
        (0.99343, 0.49575, None),
        (-27.08355, 0.22084, 1.69896),
        (-6.45838, 0.01667, None),
        (24.88625, 0.08333, 1.62606),  # 5
        (1.23685, 0.1734, None),
        (1.45044, 0.08805, 1.67),
        (0.946, 0.02791, None),
        (0.95138, 0.29771, 1.72342),
        (3.04656, d10, None),  # 10
        (1.05238, 0.14826, 1.60717),
        (-118.71302, 0.14014, None),
        (INF, 0.03642, None),
        (1.78737, 0.10159, 1.60738),
        (5.70494, 0.06198, None),  # 15
        (1.96287, 0.07715, 1.62299),
        (12.42392, 0.08463, None),
        (-0.97642, 0.13333, 1.80518),
        (1.52402, 0.05417, None),
        (-2.65938, 0.11667, 1.72),  # 20
        (-0.91615, 0.02917, None),
        (-7.67927, 0.10417, 1.7725),
        (-1.45012, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159865A/embodiment-iii")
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
