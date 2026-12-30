"""Zoom lens, 10 elements, 4.886 to 44.946 mm, f/1.49 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.7, 13.389, 6.099, 1.0, 2.119084),
    2: (9.807, 4.276, 1.501, 5.598, 2.108318),
    3: (12.45, 1.633, 4.968, 2.132, 2.121456),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-1.46313, -0.000671083, -2.14482e-05),
    11: (-0.754703, -0.000178353, 9.08433e-08),
    12: (-6.04953, 2.71911e-06, 8.94155e-08),
    17: (0.292653, -0.000224651, -9.28589e-06),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (48.298, 0.9, 1.80518),  # 1
        (17.769, 4.53, 1.60311),
        (-67.792, 0.2, None),
        (14.615, 2.67, 1.6968),
        (42.519, d5, None),  # 5
        (42.519, 0.6, 1.7725),
        (4.84, 2.15, None),
        (-6.475, 0.8, 1.66547),
        (5.884, 1.8, 1.80518),
        (-317.238, d10, None),  # 10
        (7.718, 4.6, 1.66547),
        (-12.767, 0.1, None),
        (15.123, 2.4, 1.51633),
        (-37.47, 0.1, None),
        (-47.282, 0.6, 1.84666),  # 15
        (6.34, d16, None),
        (8.043, 2.5, 1.5145),
        (-25.947, d18, None),
        (INF, 4.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978152A/second-embodiment")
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
out["fw_f1"] = None  # this program cannot calculate it
out["fw_f2"] = None  # this program cannot calculate it
out["fw_f3"] = None  # this program cannot calculate it
out["fw_f4"] = None  # this program cannot calculate it
print(json.dumps(out))
