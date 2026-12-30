"""Zoom lens, 7 elements, 36 to 77.8 mm, f/4.1 to 5.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14
    1: (29.25441, 48.90437),
    2: (3.00037, 80.82031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.8058e-06, 3.2117e-09, -1.1196e-10, 8.1852e-17),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (142.1176, 1.6, 1.796681),  # 1
        (19.0548, 7.0156, None),
        (27.331, 2.5, 1.860741),
        (44.3481, d4, None),
        (INF, 0.4, None),  # 5
        (45.8539, 2.0, 1.5168),
        (1876.9512, 0.1, None),
        (28.1454, 2.5, 1.622801),
        (88.0612, 0.1, None),
        (23.2854, 5.0, 1.60311),  # 10
        (-43.8658, 5.5, 1.80384),
        (16.6905, 1.8308, None),
        (-171.2797, 2.3, 1.79631),
        (-33.8193, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452134A/embodiment-5")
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
