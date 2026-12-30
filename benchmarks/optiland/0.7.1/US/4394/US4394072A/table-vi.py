"""Zoom lens, 10 elements, 79.861 to 199.65 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d18
    1: (2.5, 22.573, 33.722, 55.92),
    2: (34.555, 5.531, 18.706, 55.92),
    3: (49.683, 8.112, 1.0, 55.92),
}


def rows(d4, d6, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (65.576, 3.5, 1.805),  # 1
        (44.684, 1.972, None),
        (46.026, 8.0, 1.517),
        (-317.625, d4, None),
        (-146.243, 1.5, 1.517),  # 5
        (103.458, d6, None),
        (-93.56, 1.5, 1.62),
        (27.901, 3.0, 1.785),
        (59.343, d9, None),
        (147.878, 4.0, 1.517),  # 10
        (-128.265, 0.2, None),
        (45.685, 6.2, 1.517),
        (-35.57, 1.5, 1.785),
        (-137.296, 20.646, None),
        (-339.846, 6.0, 1.785),  # 15
        (-56.094, 18.339, None),
        (-28.316, 1.5, 1.785),
        (-68.92, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-vi")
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
