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
    2: (1.408, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.84818, 0.0050977, 0.00041221, 2.1795e-05, -5.8693e-06),
    2: (-10.03, 0.022359, -0.0080928, 0.0015623, -0.00013087),
}  # fmt: skip


def rows(d2, d3):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (2.065, 2.6, 1.4981),  # 1
        (-5.14, d2, None),
        (INF, d3, 1.58),
        (INF, 0.0, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724335A/example-1")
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
