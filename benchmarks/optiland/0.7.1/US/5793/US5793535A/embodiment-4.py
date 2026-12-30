"""Zoom lens, 10 elements, 39.3 to 155.02 mm, f/4.5 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (3.11, 18.21, 9.548401),
    2: (19.1, 5.57, 53.105373),
    3: (23.09, 2.3, 86.240539),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.5197e-05, -6.8199e-08, 2.0809e-09),
    15: (0.0, 3.2729e-05, -3.3728e-08, 1.2831e-09),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-23.81, 2.0, 1.734),  # 1
        (74.09, 3.88, 1.48749),
        (-20.097, 0.1, None),
        (33.281, 3.76, 1.48749),
        (-105.921, d5, None),  # 5
        (-15.966, 1.5, 1.83481),
        (20.339, 2.3, 1.84666),
        (117.876, 0.1, None),
        (22.771, 2.6, 1.84666),
        (14.683, 2.58, 1.56883),  # 10
        (-39.81, 0.1, None),
        (88.891, 2.65, 1.58913),
        (-18.242, 1.0, None),
        (INF, d14, None),
        (-31.463, 4.0, 1.58547),  # 15
        (-20.701, 4.04, None),
        (-13.0, 2.0, 1.618),
        (189.593, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793535A/embodiment-4")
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
