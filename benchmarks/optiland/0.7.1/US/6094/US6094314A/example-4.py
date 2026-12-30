"""Zoom lens, 2 elements, 5 to 9 mm, f/2.8 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8
    1: (28.4191, 9.19),
    2: (14.5295, 10.1),
    3: (6.813, 11.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1633465, 9.26461e-06, -3.832943e-07, -1.235999e-08, 8.779947e-11),
    4: (0.3237935, -0.001424585, -1.798425e-05, -2.372833e-07, -3.022523e-07),
    6: (-3.381935, 2.563489e-08, -4.567303e-09, 3.878218e-10, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (92.644382, 2.0, 1.49241),  # 1
        (10.17473, d2, None),
        (INF, 2.703972, None),
        (-24.280255, 6.063824, 1.670029),
        (-6.393905, 3.791122, None),  # 5
        (89569.502666, 0.0, 1001.0),
        (INF, 1.5, 1.49241),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094314A/example-4")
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
