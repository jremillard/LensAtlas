"""Zoom lens, 6 elements, 4.898 to 8.728 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d10, d14
    1: (5.24, 1.927, 0.5),
    2: (2.568, 4.599, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.541916, -0.000217713, -0.000146712, 6.92152e-06, 4.36252e-07),
    2: (0.062104, 0.00117334, -0.000175252, -6.45287e-05, 1.36159e-05),
    9: (-5.002061, -0.0343674, -0.00812569, -0.00139806, -0.00015173),
    10: (-4.167022, -0.00350275, -0.0058933, -0.000121543, 0.000407579),
}  # fmt: skip


def rows(d2, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (52.114, 0.6, 1.543),  # 1
        (3.708, d2, None),
        (2.925, 1.117, 1.804),
        (-11.208, 0.558, None),
        (-4.977, 0.572, 1.805),  # 5
        (4.84, 0.145, None),
        (2.85, 1.115, 1.517),
        (10.275, 0.2, None),
        (3.938, 0.798, 1.52),
        (2.864, d10, None),  # 10
        (-26.937, 1.33, 1.713),
        (-7.622, 0.597, None),
        (INF, 0.3, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046453B1/embodiment-5")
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
