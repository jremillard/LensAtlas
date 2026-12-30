"""Zoom lens, 17 elements, 36 to 102.001 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d28
    1: (4.0893, 18.1332, 15.931, 43.12101),
    2: (19.2524, 11.6433, 9.7578, 51.887091),
    3: (32.4768, 5.5205, 6.587, 58.127006),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.461e-06, -1.156e-07, 6.83e-10, -4.316e-12),
    26: (0.0, -9.459e-06, -3.31e-08, 1.96e-10, -6.054e-13),
}  # fmt: skip


def rows(d5, d14, d19, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (160.001, 2.2, 1.86074),  # 1
        (77.254, 11.5, 1.5186),
        (-264.69, 0.1, None),
        (46.775, 8.5, 1.62041),
        (121.025, d5, None),  # 5
        (829.431, 1.7, 1.7481),
        (22.0, 0.03, 1.49712),
        (19.522, 5.55, None),
        (-68.286, 2.5, 1.59507),
        (-31.061, 1.7, 1.79668),  # 10
        (62.248, 0.35, None),
        (34.73, 9.0, 1.69911),
        (-14.755, 1.7, 1.86994),
        (-292.136, d14, None),
        (94.29, 4.3, 1.4645),  # 15
        (-100.001, 3.0, None),
        (46.323, 10.3, 1.51823),
        (-27.173, 2.0, 1.86074),
        (-77.467, d19, None),
        (57.255, 6.0, 1.79631),  # 20
        (-75.244, 0.15, None),
        (30.552, 3.9, 1.56883),
        (88.801, 3.35, None),
        (-97.793, 1.85, 1.80384),
        (28.388, 4.8, None),  # 25
        (-80.75, 0.05, 1.49712),
        (-70.0, 2.5, 1.51823),
        (-50.329, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191476A/embodiment-2")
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
