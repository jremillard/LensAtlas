"""Zoom lens, 10 elements, 21.5 to 40.43 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20
    1: (28.13, 41.18),
    2: (0.79, 60.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.345e-05, 2.447e-09, 3.162e-11, 3.393e-14),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (64.249, 2.4, 1.78797),  # 1
        (23.675, 4.35, None),
        (44.977, 2.0, 1.49823),
        (22.143, 4.0, None),
        (38.293, 2.0, 1.78797),  # 5
        (23.472, 8.85, None),
        (30.745, 3.0, 1.72825),
        (64.848, d8, None),
        (82.52, 1.8, 1.6727),
        (-82.687, 1.0, None),  # 10
        (INF, 2.0, None),
        (27.869, 3.0, 1.6223),
        (-20.53, 1.0, 1.79631),
        (39.101, 0.1, None),
        (27.071, 5.0, 1.54739),  # 15
        (-285.62, 4.17, None),
        (125.878, 1.5, 1.80518),
        (21.151, 2.0, None),
        (186.118, 5.0, 1.62041),
        (-24.269, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-5")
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
