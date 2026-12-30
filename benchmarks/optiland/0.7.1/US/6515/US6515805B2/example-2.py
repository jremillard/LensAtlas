"""Zoom lens, 3 elements, 1.7 to 3.2 mm, f/3.1 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.085  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (3.291, 0.8, 1.300577),
    2: (1.655, 1.465, 1.300044),
    3: (0.8, 2.125, 1.300136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0017282, -0.0012098, -8.6144e-05, 9.4067e-06),
    2: (0.0, 0.00025673, 0.019207, -0.0064417, 0.0),
    3: (0.0, -0.002065, -0.027673, 0.023767, 0.0),
    6: (0.0, -0.076423, 0.40252, -0.59172, 0.0),
    7: (-0.42704, 0.014827, 0.10521, -0.069664, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-11.843, 0.8, 1.522),  # 1
        (2.0, d2, None),
        (2.298, 1.741, 1.84666),
        (1.6, 0.168, None),
        (INF, 0.1, None),  # 5
        (1.6, 1.4, 1.58913),
        (-2.488, d7, None),
        (INF, 0.8, 1.5168),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-2")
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
