"""Zoom lens, 10 elements, 80.005 to 196.018 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d7, d10, d17
    1: (3.5, 18.869, 31.155, 75.03),
    2: (32.409, 4.5, 16.616, 75.03),
    3: (43.638, 8.386, 1.5, 75.03),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (77.143, 3.5, 1.785),  # 1
        (50.796, 8.0, 1.517),
        (-424.888, 0.35, None),
        (138.883, 4.0, 1.517),
        (279.201, d5, None),  # 5
        (-240.108, 2.8, 1.517),
        (93.515, d7, None),
        (-81.076, 1.8, 1.717),
        (20.653, 4.5, 1.785),
        (64.103, d10, None),  # 10
        (32.581, 8.5, 1.569),
        (-21.688, 1.5, 1.785),
        (-108.157, 13.343, None),
        (346.679, 5.446, 1.785),
        (-35.622, 7.223, None),  # 15
        (-22.672, 1.5, 1.785),
        (-68.521, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-ii")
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
