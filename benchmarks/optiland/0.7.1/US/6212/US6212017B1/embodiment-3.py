"""Zoom lens, 14 elements, 28.91 to 82 mm, f/3.2 to 4.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d19, d27
    1: (3.0, 13.61, 5.57, 41.52),
    2: (13.06, 8.1, 3.21, 52.15),
    3: (27.15, 2.83, 1.01, 68.44),
}

ASPHERES = {  # surface: K, A4
    24: (-1.0, -3.5072e-05),
}  # fmt: skip


def rows(d5, d12, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1519.075, 1.5, 1.84666),  # 1
        (124.575, 5.6, 1.6968),
        (-202.759, 0.1, None),
        (51.063, 5.0, 1.6968),
        (109.17, d5, None),  # 5
        (123.289, 1.1, 1.804),
        (16.564, 4.6, None),
        (-61.473, 3.6, 1.72825),
        (-17.635, 1.2, 1.804),
        (48.33, 0.1, None),  # 10
        (30.183, 2.6, 1.84666),
        (85.318, d12, None),
        (INF, 1.2, None),
        (24.716, 3.2, 1.58913),
        (71.151, 0.1, None),  # 15
        (33.928, 3.4, 1.51633),
        (-73.522, 0.9, None),
        (-31.236, 1.1, 1.62588),
        (5065.591, d19, None),
        (48.466, 3.62, 1.58913),  # 20
        (-45.084, 0.15, None),
        (31.837, 4.6, 1.6968),
        (-49.353, 0.1, None),
        (-229.852, 1.0, 1.8061),
        (20.292, 4.54, None),  # 25
        (-21.624, 2.0, 1.801),
        (-20.849, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6212017B1/embodiment-3")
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
