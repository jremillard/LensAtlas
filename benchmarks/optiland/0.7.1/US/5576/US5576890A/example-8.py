"""Zoom lens, 17 elements, 28.8 to 77.46 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d29
    1: (42.41, 1.78, 10.68, 50.01058),
    2: (13.39, 11.78, 6.23, 54.825385),
    3: (1.74, 21.78, 1.79, 59.639745),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.78122e-07, 2.31162e-10, -7.07093e-14),
    27: (0.0, -1.9333e-06, -4.86862e-09, 3.0832e-12),
}  # fmt: skip


def rows(d7, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (75.223, 2.2, 1.83481),  # 1
        (37.278, 16.0, None),
        (-1600.958, 2.0, 1.83481),
        (32.493, 5.5, 1.84666),
        (71.677, 1.5, None),  # 5
        (50.112, 3.0, 1.84666),
        (61.032, d7, None),
        (74.083, 1.5, 1.84666),
        (32.486, 7.5, 1.713),
        (-289.769, 0.1, None),  # 10
        (76.844, 5.5, 1.7725),
        (-151.673, 1.4, 1.84666),
        (340.344, 0.1, None),
        (54.698, 4.5, 1.7725),
        (1076.398, d15, None),  # 15
        (INF, 1.0, None),
        (179.919, 4.1, 1.84666),
        (-29.32, 1.1, 1.7725),
        (55.441, 2.9, None),
        (-32.601, 1.1, 1.83481),  # 20
        (199.184, d21, None),
        (-146.326, 1.4, 1.84666),
        (-238.52, 3.8, 1.713),
        (-31.546, 0.1, None),
        (-92.279, 2.8, 1.6968),  # 25
        (-56.757, 0.1, None),
        (125.405, 5.0, 1.713),
        (-38.566, 1.4, 1.84666),
        (-373.726, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-8")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
