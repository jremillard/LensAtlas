"""Zoom lens made on two glass wafers, 2.15 to 4.29 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.11  # no value depends on it

POSITIONS = {  # d4, d8
    1: (0.044505, 3.955),
    2: (1.401871, 2.591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.04914, 0.5497, -4.522, 14.91, -21.85, 11.94),
    4: (0.0, -0.1225, 1.44, -12.51, 50.96, -95.96, 68.3),
    5: (0.0, -0.08855, 2.33, -14.67, 45.57, -51.41, 0.0),
    8: (0.0, 0.4078, -2.986, 36.19, -168.3, 295.6, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-2.587398, 0.02, 1.481),  # 1
        (INF, 0.4, 1.525),
        (INF, 0.02, 1.481),
        (3.530633, d4, None),
        (1.027796, 0.193778, 1.481),  # 5
        (INF, 0.4, 1.525),
        (INF, 0.07304748, 1.481),
        (-7.719257, d8, None),
        (INF, 0.4, 1.525),
        (INF, 0.04, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/z-vga-w")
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
out["image"] = focus(lens)
out["ftele"] = None  # this program cannot calculate it
out["fwide"] = None  # this program cannot calculate it
print(json.dumps(out))
