"""Zoom lens, 4 elements, 7.493 to 12.488 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.37  # no value depends on it

POSITIONS = {  # d3, d4, d6, d8
    1: (0.1, 2.7, 2.26, 0.75),
    2: (2.91, 7.04, 0.75, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.604, 0.001677, 0.000302, 4.8e-05, -3e-06),
    6: (-4.974, 0.002898, 0.000591, 9.3e-05, -5e-06),
}  # fmt: skip


def rows(d3, d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (8.176, 1.94, 1.517),  # 1
        (-5.919, 0.59, 1.62),
        (-39.92, d3, None),
        (INF, d4, None),
        (6.244, 2.02, 1.53),  # 5
        (-6.387, d6, None),
        (-4.193, 1.0, 1.847),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145731B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
