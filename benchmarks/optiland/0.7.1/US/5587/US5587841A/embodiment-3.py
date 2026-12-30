"""Zoom lens, 9 elements, 29 to 87.01 mm, f/3.6 to 9.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.68, 10.83, 8.437479),
    2: (9.32, 5.1, 26.500537),
    3: (17.67, 1.5, 55.4839),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.3732e-05, -5.1631e-08, 1.3376e-09),
    14: (0.0, 5.7141e-05, 6.8411e-08, 2.1756e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-62.085, 1.5, 1.84666),  # 1
        (-197.883, 0.1, None),
        (150.182, 2.36, 1.7725),
        (-65.438, d4, None),
        (-19.051, 1.35, 1.83481),  # 5
        (13.187, 3.26, 1.80518),
        (-85.771, 1.08, None),
        (22.433, 4.27, 1.48749),
        (-10.602, 1.5, 1.84666),
        (-42.096, 1.68, None),  # 10
        (60.817, 2.87, 1.73077),
        (-16.711, 0.75, None),
        (INF, d13, None),
        (-110.636, 2.82, 1.58547),
        (-30.467, 4.3, None),  # 15
        (-11.324, 1.4, 1.7725),
        (-1043.725, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587841A/embodiment-3")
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
