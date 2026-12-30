"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.83 to 1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (35.411, 2.7, 10.1, 7.0, 9.655261),
    2: (18.273, 19.838, 8.653, 8.447, 9.654021),
    3: (1.999, 36.112, 10.598, 6.502, 9.654059),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-2.423, 0.00020643, -6.8665e-07, -3.7424e-10),
    11: (-3.7509, 1.821e-05, 1.3638e-07, -4.3128e-10),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (39.2, 1.8, 1.84666),  # 1
        (23.58, 1.3, None),
        (24.835, 6.0, 1.7725),
        (439.725, d4, None),
        (-53.816, 1.0, 1.7725),  # 5
        (9.8, 3.2, None),
        (17.999, 2.7, 1.84666),
        (42.31, d8, None),
        (INF, 1.8, None),
        (82.133, 3.1, 1.67),  # 10
        (-40.814, d11, None),
        (44.629, 1.4, 1.84666),
        (14.915, 5.2, 1.691),
        (-24.568, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-8")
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
