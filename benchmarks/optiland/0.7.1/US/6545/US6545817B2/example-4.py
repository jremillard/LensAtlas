"""Projector zoom lens, 11 elements, 17 to 14.4 mm, f/2.33 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d24
    1: (7.303, 2.1, 3.979, 4.859, 9.001039),
    2: (10.223, 1.9, 2.789, 3.328, 9.001432),
    3: (14.35, 1.528, 2.063, 0.3, 9.001022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.4483, 2.1508e-06, -8.1513e-09, 2.0719e-11, -2.3444e-14),
}  # fmt: skip


def rows(d6, d11, d14, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (56.664, 3.0, 1.5168),  # 1
        (30.851, 0.3, None),
        (26.63, 4.0, 1.5251),
        (17.0, 14.284, None),
        (76.538, 2.0, 1.5168),  # 5
        (22.445, d6, None),
        (35.146, 6.267, 1.7552),
        (-369.248, 0.3, None),
        (17.179, 5.241, 1.62041),
        (10.643, 10.108, None),  # 10
        (INF, d11, None),
        (55.621, 3.267, 1.7552),
        (31.128, 8.0, 1.5168),
        (-15.521, d14, None),
        (-18.828, 2.0, 1.7552),  # 15
        (58.974, 1.911, None),
        (-112.156, 4.795, 1.62041),
        (-27.276, 0.3, None),
        (72.945, 7.678, 1.62041),
        (-43.85, d20, None),  # 20
        (63.631, 6.307, 1.717),
        (-122.093, 2.0, None),
        (INF, 21.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545817B2/example-4")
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
