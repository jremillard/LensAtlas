"""Zoom lens, 7 elements, 39 to 125 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14
    1: (1.45, 13.83, 8.590394),
    2: (5.07, 7.8, 24.886375),
    3: (8.0, 1.7, 75.596023),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.859e-06, -1.207e-07, 0.0),
    11: (0.0, -7.942e-06, 1.216e-06, -3.847e-09),
    12: (0.0, -8.412e-05, 1.103e-06, -7.373e-09),
}  # fmt: skip


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.851, 2.27, 1.48068),  # 1
        (34.968, 1.58, None),
        (-12.894, 1.8, 1.84699),
        (-52.929, 0.6, None),
        (-103.055, 2.4, 1.54567),  # 5
        (-12.455, d6, None),
        (27.571, 3.16, 1.49814),
        (-11.911, 1.4, 1.804),
        (-24.984, 1.0, None),
        (INF, d10, None),  # 10
        (-60.108, 2.53, 1.58547),
        (-27.576, 3.93, None),
        (-10.473, 1.5, 1.75115),
        (-49.458, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735021B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
