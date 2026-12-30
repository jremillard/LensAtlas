"""Zoom lens, 7 elements, 38.987 mm, f/5.57 to 12.95. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d15
    1: (2.5, 11.06, 10.014395),
    2: (7.56, 6.0, 26.162617),
    3: (11.51, 2.05, 57.965336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 8.2881e-06, 2.05525e-08, 2.70369e-07, -2.65756e-09, -1.23506e-10),
    10: (0.0, 0.000184138, 3.28778e-06, -1.33644e-07, 2.42402e-08, -8.59865e-10),
    12: (0.0, 9.14163e-05, -6.83379e-06, 4.04293e-07, -9.35746e-09, 8.41597e-11),
    13: (0.0, -4.8554e-05, -3.46263e-06, 1.54908e-07, -3.02491e-09, 2.29389e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-33.4, 1.0, 1.84666),  # 1
        (-54.607, 0.2, None),
        (17.635, 2.97, 1.497),
        (-159.899, d4, None),
        (-15.76, 1.0, 1.788),  # 5
        (26.866, 0.21, None),
        (12.999, 2.5, 1.56732),
        (217.826, 1.0, None),
        (30.227, 2.57, 1.58313),
        (-15.201, 0.8, None),  # 10
        (INF, d11, None),
        (-27.082, 2.5, 1.58423),
        (-24.253, 2.94, None),
        (-9.325, 1.5, 1.72916),
        (-45.282, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710935B2/example-4")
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
