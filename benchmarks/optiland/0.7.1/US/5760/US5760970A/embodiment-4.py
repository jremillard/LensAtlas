"""Zoom lens, 6 elements, 38.1 to 116.52 mm, f/5 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.247, 16.772, 7.802621),
    2: (11.861, 7.865, 33.381429),
    3: (18.35, 2.574, 73.023722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.16689, -3.37964e-06, -4.18889e-08, 3.57489e-10, -3.91696e-12),
    7: (-0.97484, -8.62646e-07, 1.66534e-06, -9.15615e-08, 1.95259e-09),
    9: (-0.31011, 5.5029e-05, -1.40617e-06, 8.81296e-08, -1.85552e-09),
    11: (-0.45746, -4.63952e-05, 1.01851e-07, -1.03655e-09, 3.01739e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.173, 4.199, 1.84666),  # 1
        (15.965, 0.1, None),
        (11.864, 3.019, 1.51742),
        (20.558, d4, None),
        (INF, 1.594, None),  # 5
        (-10.475, 2.845, 1.834),
        (-17.44, 0.1, None),
        (38.134, 3.333, 1.48749),
        (-11.815, d9, None),
        (-23.676, 3.484, 1.68893),  # 10
        (-17.817, 0.8, None),
        (-15.008, 1.6, 1.62041),
        (204.996, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760970A/embodiment-4")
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
