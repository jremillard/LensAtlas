"""Zoom lens, 4 elements, 8 to 16.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d9
    1: (28.223, 1.0, 5.896, 0.203, 14.999072),
    2: (16.488, 8.147, 5.379, 0.22, 15.498505),
    3: (2.082, 8.407, 1.2, 0.81, 19.094321),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 0.00034472, 8.7251e-06, -6.3995e-08),
}  # fmt: skip


def rows(d2, d4, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (102.6593, 1.0, 1.54771),  # 1
        (12.2064, d2, None),
        (24.4554, 2.0937, 1.6968),
        (-41.7224, d4, None),
        (INF, d5, None),  # 5
        (-6.3847, 0.9, 1.78472),
        (-46.282, d7, None),
        (32.9816, 1.5804, 1.7725),
        (-7.0263, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-13")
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
