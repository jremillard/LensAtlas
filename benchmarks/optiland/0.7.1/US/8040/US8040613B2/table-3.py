"""Zoom lens, 12 elements, 6.942 to 19.617 mm, f/3.72 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d20, d27
    1: (0.80028, 6.16452, 4.46935, 5.74099, 1.35704, 0.599352),
    2: (6.50053, 1.00014, 3.93342, 3.17604, 3.92204, 0.600338),
    3: (10.23411, 1.00014, 0.19991, 1.39989, 5.69818, 0.599999),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -6.6201e-05, -1.3446e-07, 1.9503e-09),
    6: (0.0, -8.601e-05, 3.5001e-07, -4.6387e-09),
    13: (0.0, -0.00025857, -1.6588e-05, 3.5872e-08),
    14: (0.0, 0.00013216, -1.5403e-05, 0.0),
    18: (-4.5447, 0.00038033, -1.1204e-05, 2.1159e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (17.4312, 0.8, 2.00069),  # 1
        (8.2354, 1.8, None),
        (INF, 7.4, 2.00069),
        (INF, 0.2, None),
        (15.7128, 2.2, 1.76802),  # 5
        (-23.937, d6, None),
        (-19.176, 0.6, 1.755),
        (8.9392, 0.71, None),
        (-80.957, 0.6, 1.755),
        (6.6255, 1.35, 2.00069),  # 10
        (27.847, d11, None),
        (INF, d12, None),
        (8.2898, 2.5, 1.58313),
        (-11.8097, 0.2, None),
        (8.8076, 2.5, 1.568829),  # 15
        (-10.7395, 0.6, 1.90366),
        (8.9118, d17, None),
        (10.6467, 2.7, 1.59201),
        (-7.2329, 0.6, 2.00069),
        (-11.9754, d20, None),  # 20
        (-8.0256, 0.6, 2.00069),
        (7.6826, 2.3, 1.94595),
        (-20.0633, 0.5528, None),
        (INF, 0.65, 1.54437),
        (INF, 1.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040613B2/table-3")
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
