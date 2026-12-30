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
    1: (16.008, 7.196, 36.898997),
    2: (1.2, 1.4, 53.662914),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.829e-06, -2.078e-08, -4.786e-11),
}  # fmt: skip


def rows(d7, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (50.915, 1.5, 1.7859),  # 1
        (18.677, 7.201, None),
        (95.348, 1.5, 1.804),
        (22.551, 0.28, 1.53256),
        (18.0, 8.314, None),  # 5
        (37.544, 3.52, 1.84666),
        (127.898, d7, None),
        (53.582, 4.468, 1.51742),
        (-21.269, 1.5, 1.804),
        (-63.353, d10, None),  # 10
        (INF, 1.288, None),
        (321.162, 2.877, 1.60285),
        (-29.502, 0.861, None),
        (24.96, 4.828, 1.48749),
        (-23.877, 1.5, 1.834),  # 15
        (90.211, 10.07, None),
        (63.256, 1.5, 1.84666),
        (25.491, 1.671, None),
        (-81.972, 2.558, 1.58913),
        (-25.305, 0.1, None),  # 20
        (-94.077, 2.187, 1.58913),
        (-39.658, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-1")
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
