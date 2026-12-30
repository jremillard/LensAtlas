"""Zoom lens, 9 elements, 28.993 to 81.847 mm, f/3.68 to 10.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (7.031, 8.05),
    2: (2.06, 53.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-14.2260442053, 9.457734331332e-05, 4.974152040778e-06, -5.781046970933e-08, 5.486767653756e-10),
    14: (-0.676377705, 3.996822694902e-05, 2.492726584456e-06, -1.881033826834e-09, -1.214108316474e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.243, 2.3, 1.54072),  # 1
        (90.144, 0.95, None),
        (-28.817, 3.5, 1.834),
        (9.32, 0.5, None),
        (14.283, 3.71, 1.69895),  # 5
        (-36.931, 0.1, None),
        (29.512, 3.14, 1.497),
        (-7.44, 3.36, 1.834),
        (-13.946, 0.1, None),
        (-86.53, 1.92, 1.5168),  # 10
        (-12.051, 1.0, None),
        (INF, d12, None),
        (-27.449, 3.11, 1.72342),
        (-14.671, 1.5, None),
        (-9.182, 1.75, 1.72),  # 15
        (-25.279, 2.91, None),
        (-9.527, 1.3, 1.713),
        (-24.072, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5596453A/table-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
