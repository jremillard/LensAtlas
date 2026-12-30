"""Zoom lens, 13 elements, 36.033 to 103 mm, f/3.6 to 4.3. Optiland 0.7.1.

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
    1: (1.8185, 14.4699, 8.7976, 41.48586),
    2: (14.9331, 8.8867, 7.5612, 48.30543),
    3: (25.9585, 2.4707, 8.2439, 54.03872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.308e-06, -9.156e-08, 7.541e-10, -3.154e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.396, 3.8, 1.6968),
        (52.877, d5, None),  # 5
        (61.938, 1.5, 1.6968),
        (13.009, 5.1, None),
        (-24.778, 2.4, 1.80458),
        (-16.249, 1.2, 1.7481),
        (172.526, 0.2, None),  # 10
        (29.98, 2.3, 1.80458),
        (80.762, d12, None),
        (42.555, 3.5, 1.5168),
        (-38.088, 0.1, None),
        (21.789, 6.2, 1.50137),  # 15
        (-21.658, 3.0, 1.80384),
        (56.88, d17, None),
        (293.077, 4.5, 1.6172),
        (-22.932, 0.1, None),
        (80.751, 3.3, 1.6516),  # 20
        (-61.128, 2.4, None),
        (-19.591, 1.2, 1.79631),
        (-274.524, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-7")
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
