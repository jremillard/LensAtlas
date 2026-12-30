"""Zoom lens, 3 elements, 24 to 45.12 mm, f/6.73 to 12.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (17.0273, 5.308541),
    2: (12.3284, 16.13552),
    3: (9.32904, 29.12819),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.21525, -0.000445304, 4.70462e-06, -3.82314e-07, 1.03888e-08),
    2: (-30.0, -0.000137107, 5.86572e-06, -1.75467e-07, 1.23349e-08),
    5: (0.553798, 1.94252e-05, -7.41574e-08, 4.70217e-09, 8.32036e-11),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-19.8996, 3.0, 1.755),  # 1
        (487.302, 1.08, None),
        (53.2066, 3.0, 1.62668),
        (-9.06012, d4, None),
        (-12.2814, 1.0, 1.624288),  # 5
        (-187.372, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-7")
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
