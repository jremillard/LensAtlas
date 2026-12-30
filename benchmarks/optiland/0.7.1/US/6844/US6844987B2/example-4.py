"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (6.57, 7.57106),
    2: (3.18, 17.705711),
    3: (0.83, 31.479233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.015066, -0.000122, 1.9127e-06, 4.0644e-08, 1.1997e-08, -2.8276e-10),
    4: (-1.4875, 0.000162, 1.0646e-06, 1.9147e-07, 1.0384e-08, -2.0742e-10),
    8: (1.3154, 1.3857e-05, 2.1847e-06, -3.8596e-08, 2.9601e-10, -1.0769e-12),
    9: (-0.237742, -0.000114, 1.8482e-06, -6.709e-08, 9.1198e-10, -7.866e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-21.283, 0.9, 1.72825),  # 1
        (11.559, 0.15, None),
        (10.403, 3.0, 1.6841),
        (-21.877, 3.3, None),
        (-150.218, 1.0, 1.84666),  # 5
        (15.344, 3.6, 1.72342),
        (-11.345, d7, None),
        (-52.443, 3.1, 1.5247),
        (-22.217, 4.15, None),
        (-8.9133, 1.3, 1.8042),  # 10
        (-57.712, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844987B2/example-4")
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
