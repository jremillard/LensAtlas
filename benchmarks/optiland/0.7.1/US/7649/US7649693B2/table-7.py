"""Zoom lens, 14 elements, 12.1 to 48.4 mm, f/2.85 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.61  # no value depends on it

POSITIONS = {  # d2, d11, d17, d22, d26
    1: (1.0, 44.445, 11.498, 9.853, 2.0),
    2: (25.829, 16.793, 9.507, 13.825, 11.681),
    3: (52.0, 1.0, 5.693, 25.064, 20.788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.02e-05, -8.79e-09, 1.03e-11, -3.46e-15),
    13: (0.0, -1.22e-05, 1.66e-08, -2.43e-10, 1.31e-12),
    14: (0.0, 7.35e-06, 2.51e-08, -2.59e-10, 1.48e-12),
    18: (0.0, -7.12e-06, -2.49e-08, 4.13e-11, -5.99e-13),
    19: (0.0, 1.94e-05, -7.46e-09, 7.91e-12, 9.22e-14),
    25: (0.0, -1.66e-06, 2.72e-08, -2.26e-10, 7.31e-13),
}  # fmt: skip


def rows(d2, d11, d17, d22, d26):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (143.348, 4.5, 1.6968),  # 1
        (373.253, d2, None),
        (79.544, 0.2, 1.5273),
        (48.173, 1.6, 1.883),
        (19.849, 11.44, None),  # 5
        (446.917, 1.2, 1.835),
        (27.807, 8.962, None),
        (59.203, 6.0, 1.9229),
        (-196.687, 1.641, None),
        (-53.186, 2.927, 1.7725),  # 10
        (-200.818, d11, None),
        (INF, 2.0, None),
        (24.772, 6.0, 1.4875),
        (-37.719, 1.0, None),
        (27.651, 6.0, 1.497),  # 15
        (-319.491, 1.0, 1.834),
        (22.57, d17, None),
        (18.223, 6.888, 1.5247),
        (-26.379, 0.8, None),
        (-50.637, 1.2, 1.883),  # 20
        (15.0, 6.84, 1.4875),
        (-35.587, d22, None),
        (-19.062, 1.2, 1.8042),
        (-80.0, 0.5, None),
        (55.153, 3.0, 1.8467),  # 25
        (-253.322, d26, None),
        (INF, 2.0, 1.5168),
        (INF, 2.0, 1.5523),
        (INF, 1.0, None),
        (INF, 0.5, 1.5567),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7649693B2/table-7")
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
