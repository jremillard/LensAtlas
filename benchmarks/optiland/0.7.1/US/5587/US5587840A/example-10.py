"""Zoom lens, 7 elements, 29.09 to 109.41 mm, f/5.7 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d15
    1: (0.5, 3.24, 2.91, 11.96, 5.836381),
    2: (7.88, 6.03, 8.74, 6.13, 23.613655),
    3: (17.66, 10.06, 12.34, 2.53, 50.221588),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.65112, -5.47628e-05, 1.29847e-06, -9.17269e-09, 4.43356e-12),
    14: (-0.572769, 8.491e-05, 7.24403e-07, -7.58132e-09, 2.20266e-11),
}  # fmt: skip


def rows(d4, d6, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (195.669, 3.31, 1.48749),  # 1
        (-39.863, 0.16, None),
        (-37.259, 1.2, 1.846659),
        (-111.494, d4, None),
        (16.244, 2.56, 1.728249),  # 5
        (23.259, d6, None),
        (INF, d7, None),
        (-10.568, 1.0, 1.834),
        (-19.878, 0.15, None),
        (39.18, 3.51, 1.48749),  # 10
        (-16.607, 0.13, None),
        (-115.296, 3.76, 1.583126),
        (-15.25, d13, None),
        (-10.597, 2.01, 1.66532),
        (-607.286, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-10")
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
