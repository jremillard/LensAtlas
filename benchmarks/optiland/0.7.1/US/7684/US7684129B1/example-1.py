"""Wide-angle lens, 2 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.270942, 0.065045, 0.985983, -0.62622, 2.738321),
    2: (9.329752, 0.01464, -17.6215, -8.8352, -877.896),
    3: (10.0096, -0.76205, 3.337396, -38.6229, -169.091),
    4: (0.510135, 0.271836, -1.15815, 3.819456, -2.71156),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.800353, 0.414264, 1.85135),  # 1
    (0.964198, 0.16, None),
    (-1.85625, 0.508718, 1.85135),
    (-0.73225, 0.170241, None),
    (INF, 0.145, 1.5168),  # 5
    (INF, 0.2, None),
    (INF, 0.35, 1.5168),
    (INF, 0.094382, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684129B1/example-1")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
