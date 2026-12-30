"""Zoom lens, 13 elements, 36.033 to 103.012 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.5511, 14.333, 9.6254, 41.19758),
    2: (12.3989, 8.2455, 8.2565, 51.03992),
    3: (23.1064, 2.2345, 7.8965, 59.52724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.616e-06, -8.343e-08, 6.9071e-10, -2.864e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.634, 3.8, 1.7335),
        (51.679, d5, None),  # 5
        (51.492, 1.5, 1.7481),
        (13.662, 5.1, None),
        (-24.72, 2.8, 1.80458),
        (-14.348, 1.2, 1.77279),
        (418.286, 0.2, None),  # 10
        (30.648, 1.9, 1.80458),
        (64.282, d12, None),
        (48.21, 3.5, 1.5168),
        (-37.593, 0.1, None),
        (21.267, 6.2, 1.50137),  # 15
        (-21.285, 3.0, 1.80384),
        (62.757, d17, None),
        (340.249, 4.5, 1.713),
        (-23.909, 0.1, None),
        (91.716, 3.3, 1.6516),  # 20
        (-72.874, 2.4, None),
        (-19.349, 1.2, 1.79631),
        (-285.532, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-5")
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
