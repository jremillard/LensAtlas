"""Zoom lens, 12 elements, 20.6 to 34 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d10, d22
    1: (14.062, 8.363, 36.900497),
    2: (1.2, 1.4, 53.809086),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.379e-06, -2.702e-08, -5.875e-11),
}  # fmt: skip


def rows(d7, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (49.801, 1.5, 1.7725),  # 1
        (18.154, 7.124, None),
        (78.507, 1.5, 1.804),
        (22.601, 0.28, 1.53256),
        (18.0, 8.542, None),  # 5
        (35.566, 3.141, 1.84666),
        (85.56, d7, None),
        (55.294, 4.011, 1.51742),
        (-21.335, 1.5, 1.804),
        (-64.253, d10, None),  # 10
        (INF, 1.612, None),
        (407.25, 2.868, 1.60323),
        (-29.307, 0.434, None),
        (25.32, 4.663, 1.48749),
        (-24.578, 1.5, 1.834),  # 15
        (120.988, 10.768, None),
        (59.183, 1.5, 1.84666),
        (24.867, 1.7, None),
        (-91.377, 2.579, 1.58913),
        (-25.913, 0.1, None),  # 20
        (-125.617, 2.112, 1.58913),
        (-47.568, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-4")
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
