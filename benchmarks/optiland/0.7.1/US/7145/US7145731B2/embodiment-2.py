"""Zoom lens, 4 elements, 7.333 to 14.014 mm. Optiland 0.7.1.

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
    1: (0.2, 0.75, 4.12, 0.8),
    2: (1.43, 7.01, 0.52, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.021025, 0.011641, -0.00769, -0.00089),
    6: (-10.0, -0.059387, 0.01753, -0.003618, -0.000233),
}  # fmt: skip


def rows(d3, d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (6.76, 1.65, 1.713),  # 1
        (-10.797, 0.6, 1.805),
        (35.208, d3, None),
        (INF, d4, None),
        (-4.789, 1.9, 1.53),  # 5
        (-2.557, d6, None),
        (-6.451, 1.0, 1.847),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145731B2/embodiment-2")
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
