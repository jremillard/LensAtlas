"""Zoom lens, 10 elements, 39.3 to 155 mm, f/4.5 to 12.5. Optiland 0.7.1.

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
    1: (3.31, 17.71, 10.986452),
    2: (16.89, 5.4, 56.166524),
    3: (20.09, 2.3, 90.901363),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.4408e-05, -9.1376e-08, 1.7896e-09),
    15: (0.0, 3.7413e-05, -7.6145e-08, 1.7857e-09),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-24.609, 2.0, 1.801),  # 1
        (259.597, 3.61, 1.56732),
        (-22.348, 0.1, None),
        (35.4, 3.69, 1.48749),
        (-91.937, d5, None),  # 5
        (-16.232, 1.5, 1.83481),
        (19.9, 3.86, 1.84666),
        (121.9, 0.1, None),
        (21.918, 2.6, 1.84666),
        (13.858, 2.58, 1.56883),  # 10
        (-42.285, 0.1, None),
        (96.536, 2.63, 1.58913),
        (-18.711, 1.0, None),
        (INF, d14, None),
        (-38.445, 2.32, 1.58547),  # 15
        (-20.798, 3.17, None),
        (-13.0, 2.0, 1.618),
        (85.936, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793535A/embodiment-6")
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
