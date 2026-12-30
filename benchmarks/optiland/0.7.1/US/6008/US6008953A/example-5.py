"""Zoom lens, 7 elements, 29.72 to 84.39 mm, f/4.6 to 10.14. Optiland 0.7.1.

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

POSITIONS = {  # d10, d14
    1: (12.68, 7.513099),
    2: (4.23, 38.392889),
    3: (1.84, 63.235181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-39.7102, 0.000183193, 1.77523e-06, -7.15102e-09, 7.62065e-10),
    12: (4.32094, -1.39729e-05, 4.95615e-08, -3.51679e-09, 3.00982e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-39.72, 1.74, 1.620041),  # 1
        (-19.387, 0.13, None),
        (-17.75, 1.25, 1.72782),
        (587.339, 0.45, None),
        (-334.722, 4.51, 1.48749),  # 5
        (-10.527, 1.25, 1.785896),
        (-15.087, 1.16, None),
        (-72.901, 2.96, 1.48749),
        (-11.161, 0.75, None),
        (INF, d10, None),  # 10
        (-57.783, 3.08, 1.72782),
        (-24.019, 4.05, None),
        (-10.743, 2.13, 1.804),
        (-100.693, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-5")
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
