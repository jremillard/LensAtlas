"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3720.6, 42.77, 191.1517),
    2: (3719.6, 17.68, 226.9702),
    3: (3718.6, 2.0, 263.5114),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (84.95091, 3.8, 1.806),  # 1
        (46.71, 6.54, None),
        (76.17801, 3.8, 1.806),
        (63.1413, 12.07, None),
        (-170.3138, 3.8, 1.713),  # 5
        (165.03217, 0.3, None),
        (81.14941, 8.0, 1.719396),
        (-2447.83496, d8, None),
        (170.76007, 6.0, 1.650846),
        (-341.42588, 0.3, None),  # 10
        (78.30954, 5.0, 1.550768),
        (251.11868, 19.53, None),
        (INF, 5.02, None),
        (-67.60575, 3.8, 1.793252),
        (132.56695, 5.9, None),  # 15
        (-139.05902, 7.07, 1.62),
        (-76.64631, 0.3, None),
        (549.48221, 8.0, 1.675587),
        (-66.20626, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
