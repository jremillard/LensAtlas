"""Zoom lens, 6 elements, 30.63 to 59 mm, f/4 to 7.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.5, 8.142687),
    2: (3.93, 20.963999),
    3: (1.11, 36.216326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001423, 2.211e-06, -1.207e-08, 0.0),
    10: (0.0, -4.668e-05, 5.764e-08, -8.369e-09, 3.325e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (13.5, 1.87, 1.48749),  # 1
        (22.81, 0.57, None),
        (-109.42, 1.5, 1.638539),
        (68.62, 2.83, None),
        (75.32, 1.37, 1.805181),  # 5
        (21.7, 1.5, None),
        (27.26, 3.07, 1.622799),
        (-12.78, d8, None),
        (-29.86, 2.62, 1.647689),
        (-19.36, 4.43, None),  # 10
        (-10.23, 1.5, 1.719995),
        (-78.02, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757556A/example-2")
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
