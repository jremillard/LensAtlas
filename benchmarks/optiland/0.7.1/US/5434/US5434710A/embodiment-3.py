"""Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d17
    1: (44.55, 7.42, 38.957598),
    2: (17.54, 5.36, 54.785885),
    3: (2.0, 3.23, 80.758806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.4698e-05, -5.759e-08, 2.1514e-10, -3.0408e-12),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (58.128, 2.07, 1.72916),  # 1
        (26.925, 7.95, None),
        (170.728, 1.6, 1.734),
        (35.33, 3.95, None),
        (30.091, 3.83, 1.78472),  # 5
        (48.099, d6, None),
        (21.734, 3.81, 1.5725),
        (-346.256, 0.13, None),
        (33.12, 2.28, 1.63854),
        (62.532, 1.46, None),  # 10
        (-55.771, 1.0, 1.78472),
        (67.074, 2.76, None),
        (INF, d13, None),
        (36.192, 4.54, 1.65844),
        (-37.405, 2.92, None),  # 15
        (-50.215, 1.38, 1.757),
        (66.89, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434710A/embodiment-3")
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
