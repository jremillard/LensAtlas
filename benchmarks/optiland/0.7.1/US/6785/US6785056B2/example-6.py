"""Zoom lens, 6 elements, 4.593 to 12.88288 mm, f/2.7298 to 4.5086. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (15.32489, 2.0, 1.2),
    2: (3.88201, 3.5, 3.15313),
    3: (1.5, 11.75031, 1.72785),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00021576, 8.8126e-06, -4.3302e-07),
    6: (0.0, -0.0015957, 2.25e-05, -1.45e-05),
    13: (0.0, 0.001762, -4.1021e-05, 2.0115e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (22.6195, 0.7, 1.7725),  # 1
        (6.0587, 2.7, None),
        (6.9219, 1.6, 1.84666),
        (8.0657, d4, None),
        (INF, 1.2, None),  # 5
        (4.0157, 1.7, 1.6935),
        (-70.6293, 0.2, None),
        (6.1392, 0.6, 1.84666),
        (2.9613, d9, None),
        (9.5613, 1.5, 1.48749),  # 10
        (102.2252, d11, None),
        (-8.1352, 1.5, 1.58913),
        (-5.2208, 0.5, None),
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.75, 1.51633),
        (INF, 1.2088, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-6")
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
