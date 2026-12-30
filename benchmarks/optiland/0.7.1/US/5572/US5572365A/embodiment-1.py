"""Zoom lens, 10 elements, 39.3 to 130 mm, f/3.8 to 9.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d18
    1: (3.11, 14.04, 9.747452),
    2: (10.35, 6.81, 30.701939),
    3: (15.43, 1.72, 70.631258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.8624e-05, 1.0699e-07, -1.3007e-09, 0.0),
    14: (0.0, 5.5463e-05, 2.3023e-08, 1.6997e-09, 2.5153e-12),
}  # fmt: skip


def rows(d4, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-33.565, 1.4, 1.84666),  # 1
        (-45.184, 0.1, None),
        (38.279, 3.36, 1.48749),
        (-56.478, d4, None),
        (-16.423, 1.4, 1.7725),  # 5
        (20.97, 2.84, 1.80518),
        (47.135, 0.2, None),
        (20.807, 1.4, 1.68893),
        (11.509, 3.59, 1.58913),
        (-71.744, 0.2, None),  # 10
        (47.275, 2.93, 1.58313),
        (-17.805, 1.21, None),
        (INF, d13, None),
        (-87.088, 2.81, 1.58547),
        (-27.513, 3.5, None),  # 15
        (-12.193, 1.5, 1.7725),
        (227.34, 2.0, 1.80518),
        (-497.868, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572365A/embodiment-1")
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
