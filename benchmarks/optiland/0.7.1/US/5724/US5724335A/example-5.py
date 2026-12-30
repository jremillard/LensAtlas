"""Disc lens for two disc thicknesses, f 3.36 mm, NA 0.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d4
    1: (1.567, 0.6),
    2: (1.376, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5975, 0.0052539, -0.0019548, 0.00057659, -6.3282e-05),
    2: (-63.575, -0.013166, 0.010593, -0.0034601, 0.00039428),
}  # fmt: skip


def rows(d3, d4):
    """Surfaces 1 to 5: radius, thickness, index."""
    return [
        (2.13, 2.6, 1.4981),  # 1
        (-4.644, 0.05, None),
        (INF, d3, None),
        (INF, d4, 1.58),
        (INF, 0.0, None),  # 5
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724335A/example-5")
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
