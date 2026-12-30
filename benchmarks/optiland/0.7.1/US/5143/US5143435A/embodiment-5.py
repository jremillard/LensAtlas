"""Zoom condenser of an endoscope light source, 6 elements, 20 to 30 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (2.5368, 6.7563),
    2: (8.756, 0.537),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (-1.0, 0.030397, -4.4557e-07, -8.1291e-09, -1.1544e-10, 7.086e-14, 8.9393e-17),
    11: (0.0, 0.0, -0.00011635, 1.3621e-08, -2.3693e-12, -7.5056e-16, 0.0),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 21.0, 1.52307),  # 1
        (-35.806, 23.2462, None),
        (-87.752, 8.5, 1.78472),
        (-12.9631, 0.5, None),
        (25.5117, 5.0, 1.78472),  # 5
        (-72.7837, d6, None),
        (-17.8771, 2.0, 1.78472),
        (37.4876, d8, None),
        (23.9643, 7.0, 1.78472),
        (-45.5117, 0.1, None),  # 10
        (14.3629, 6.0, 1.78472),
        (-231.506, 9.44, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5143435A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
