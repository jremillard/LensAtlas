"""Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (4.02, 19.37, 9.0302),
    2: (13.06, 10.31, 30.330587),
    3: (17.32, 6.05, 50.940819),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.07136e-05, 6.55687e-08, -5.89862e-11),
    3: (0.0, 2.06256e-05, -1.07901e-07, 0.0),
    5: (0.0, -0.000147086, 5.09211e-07, -4.48661e-08),
    6: (0.0, -4.11337e-05, 3.37492e-07, -9.34828e-09),
    8: (0.0, -2.90114e-05, 6.78345e-08, -2.80831e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-909.905, 1.5, 1.58547),  # 1
        (36.538, 2.57, None),
        (19.265, 6.42, 1.49176),
        (-63.275, d4, None),
        (-23.95, 7.0, 1.56907),  # 5
        (-13.365, d6, None),
        (-13.993, 1.5, 1.72916),
        (-66.591, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-4")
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
