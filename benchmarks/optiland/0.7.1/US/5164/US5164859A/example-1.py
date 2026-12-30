"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (11.48, 8.55),
    2: (3.25, 50.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 6.2440672e-05, 1.2003571e-07, 1.6918644e-08),
    11: (0.0, 7.8101779e-05, 2.2049808e-07, 5.3000777e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1000.0, 1.2, 1.73077),  # 1
        (27.138, 2.12, None),
        (-22.52, 1.2, 1.83481),
        (-158.449, 0.5, None),
        (76.8, 6.06, 1.69895),  # 5
        (-45.058, 0.94, None),
        (14.953, 6.49, 1.48749),
        (-10.946, 1.2, 1.80518),
        (-15.898, 0.1, None),
        (-141.243, 1.5, 1.49186),  # 10
        (-47.824, d11, None),
        (-34.205, 3.03, 1.80518),
        (-15.252, 2.04, None),
        (-13.151, 1.35, 1.834),
        (-34.003, 2.37, None),  # 15
        (-14.451, 1.4, 1.834),
        (-52.442, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-1")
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
