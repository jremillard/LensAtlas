"""Zoom lens, 7 elements, 29 to 77.32 mm, f/3.5 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.3, 11.13, 8.3),
    2: (7.14, 5.34, 27.13),
    3: (10.0, 2.35, 50.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.3845769e-05, -2.9857214e-07, 9.7450605e-10),
    9: (0.0, 8.2760916e-05, 1.8424225e-07, 3.9884961e-10),
    10: (0.0, 4.4248919e-05, 3.7472218e-07, -9.7513187e-10),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-44.091, 1.5, 1.834),  # 1
        (-158.262, 2.11, None),
        (172.771, 4.12, 1.6968),
        (-36.48, d4, None),
        (-20.537, 5.26, 1.7859),  # 5
        (-928.676, 2.33, None),
        (17.816, 2.3, 1.80518),
        (13.815, 7.0, 1.58913),
        (-15.87, d9, None),
        (-52.722, 2.95, 1.68893),  # 10
        (-24.052, 3.18, None),
        (-11.747, 1.4, 1.7725),
        (329.855, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315439A/example-5")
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
