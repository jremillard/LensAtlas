"""Zoom lens, 8 elements, 31.23 to 153 mm, f/4.6 to 13.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 16.37, 5.956829),
    2: (33.52, 16.63, 2.0, 66.242762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (10.432, -0.00012751, -1.969e-06, 6.2238e-08, -1.8774e-09),
    14: (0.0, 4.3482e-05, 9.5367e-08, -2.0319e-09, 9.6226e-11),
    16: (0.0, -5.6714e-05, 1.5549e-07, -5.7381e-10, 6.3284e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (429.85, 1.2, 1.65856),  # 1
        (21.446, 0.59, None),
        (22.077, 4.39, 1.62056),
        (-166.599, d4, None),
        (-80.714, 1.0, 1.87648),  # 5
        (27.313, 2.33, 1.847),
        (502.78, 0.2, None),
        (20.107, 2.09, 1.70913),
        (288.922, 0.55, None),
        (INF, d10, None),  # 10
        (-39.838, 1.0, 1.85695),
        (57.388, 2.36, None),
        (68.729, 5.0, 1.487),
        (-9.69, d14, None),
        (-13.837, 1.75, 1.697),  # 15
        (141.88, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-13")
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
print(json.dumps(out))
