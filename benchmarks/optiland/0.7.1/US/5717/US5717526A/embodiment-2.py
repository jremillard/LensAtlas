"""Zoom lens, 12 elements, 38.62 to 121.25 mm, f/4.4 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d3, d7, d10, d12, d16, d22
    1: (2.125, 1.3442, 5.0616, 2.5942, 16.8325, 9.374434),
    2: (11.783, 2.5176, 2.7148, 3.7676, 10.6206, 27.17989),
    3: (19.1049, 3.25, 1.25, 4.5, 6.4559, 45.777111),
}


def rows(d3, d7, d10, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (52.1112, 4.25, 1.5186),  # 1
        (-42.7469, 1.25, 1.86074),
        (-75.8366, d3, None),
        (-36.0071, 1.125, 1.835),
        (21.9501, 0.875, None),  # 5
        (18.8754, 2.875, 1.7552),
        (-48.9209, d7, None),
        (-22.4434, 1.125, 1.835),
        (51.102, 2.625, 1.80518),
        (167.037, d10, None),  # 10
        (149.242, 2.125, 1.5168),
        (-20.9, d12, None),
        (INF, 2.25, None),
        (22.3537, 3.75, 1.5186),
        (-14.6313, 1.125, 1.80458),  # 15
        (-34.5583, d16, None),
        (-161.2944, 3.375, 1.86074),
        (-23.198, 0.208, None),
        (-45.4744, 1.25, 1.835),
        (154.3071, 4.827, None),  # 20
        (-12.5815, 1.375, 1.835),
        (-54.1832, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5717526A/embodiment-2")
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
