"""Zoom lens, 8 elements, 36.5992 to 133 mm, f/5.11 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 14.5266, 10.7513),
    2: (3.9507, 9.979, 22.4198),
    3: (6.1316, 8.0891, 28.8572),
    4: (8.545, 6.2863, 36.2464),
    5: (11.2893, 4.5479, 44.2409),
    6: (14.0822, 2.8587, 53.1373),
    7: (17.7807, 0.8, 64.0658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-4.6946, -5.2623e-05, -2.0181e-07, 3.0244e-08, -7.5987e-11),
    11: (10.0, 2.0592e-05, -2.2486e-07, -3.8811e-09, -1.3334e-10),
    12: (-1.6255, -3.9639e-06, 2.59e-07, -1.912e-09, -1.3334e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (33.7165, 3.4, 1.497),  # 1
        (-31.6639, 0.8, 1.8061),
        (-59.8997, d3, None),
        (-17.9127, 0.8, 1.834),
        (6.1763, 2.85, 1.71736),  # 5
        (-50.6011, 1.9, None),
        (INF, 2.1, None),
        (40.3264, 3.0, 1.5145),
        (-7.1815, 0.8, 1.80518),
        (-9.4761, d10, None),  # 10
        (982.0645, 2.75, 1.68893),
        (-44.8123, 4.95, None),
        (-10.7517, 1.0, 1.755),
        (-840.6133, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333822B1/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
print(json.dumps(out))
