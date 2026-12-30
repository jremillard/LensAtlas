"""Zoom lens, 11 elements, 20.6 to 34 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d20
    1: (13.769, 9.115, 37.921949),
    2: (1.214, 1.4, 54.873531),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.901e-06, -1.641e-08, -6.366e-11),
    20: (0.0, 3.449e-06, -2.773e-09, -1.103e-10),
}  # fmt: skip


def rows(d7, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (52.836, 1.5, 1.7725),  # 1
        (18.615, 7.023, None),
        (78.317, 1.5, 1.804),
        (22.563, 0.28, 1.53256),
        (18.0, 9.124, None),  # 5
        (36.637, 3.542, 1.84666),
        (85.443, d7, None),
        (57.322, 3.941, 1.51742),
        (-22.964, 1.5, 1.804),
        (-63.439, d10, None),  # 10
        (INF, 1.652, None),
        (775.294, 2.795, 1.60323),
        (-31.022, 0.3, None),
        (26.81, 4.705, 1.48749),
        (-24.77, 1.5, 1.834),  # 15
        (202.919, 11.111, None),
        (52.016, 1.5, 1.84666),
        (23.807, 1.57, None),
        (-245.653, 3.283, 1.58913),
        (-23.366, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-3")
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
