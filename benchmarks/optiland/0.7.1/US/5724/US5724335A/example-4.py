"""Disc lens for two disc thicknesses, f 3.36 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d3
    1: (1.57, 0.6),
    2: (1.44, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.48873, -0.00050964, -0.00027161, -9.274e-06, -2.539e-06),
    2: (-22.456, 0.00077304, 0.00041238, -8.5453e-05, 8.7183e-06),
}  # fmt: skip


def rows(d2, d3):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (2.138, 2.7, 1.4981),  # 1
        (-4.473, d2, None),
        (INF, d3, 1.58),
        (INF, 0.0, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724335A/example-4")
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
out["f"] = focal_length(lens)
print(json.dumps(out))
