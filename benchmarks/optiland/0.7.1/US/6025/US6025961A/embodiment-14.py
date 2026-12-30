"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.19 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (6.652, 1.5, 3.637809),
    2: (2.938, 4.543, 3.637657),
    3: (0.8, 9.798, 3.637585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0028118, -0.00013005, 0.0, 0.0),
    3: (0.0, -0.0033947, 0.00010681, 9.7935e-05, -9.4246e-06),
    4: (0.0, -0.0041942, 0.00037617, 0.0, 0.0),
    6: (0.0, -0.0015431, 3.1837e-05, -2.4072e-06, -4.2801e-07),
    8: (0.0, 0.0030909, 0.00048021, -8.2337e-05, 1.631e-05),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-1438.89, 1.5, 1.7725),  # 1
        (2.887, 1.78, None),
        (6.354, 1.84, 1.84666),
        (9.57, d4, None),
        (INF, 0.2, None),  # 5
        (3.701, 4.83, 1.58913),
        (-4.91, 0.65, 1.84666),
        (-11.836, d8, None),
        (INF, 2.85, 1.54426),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-14")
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
