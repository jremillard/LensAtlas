"""Zoom lens, 6 elements, 36.067 to 68.079 mm, f/4.1 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (14.292, 9.507592),
    2: (8.362, 24.493376),
    3: (4.2854, 43.940934),
}


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.87, 2.5, 1.5186),  # 1
        (27.442, 2.5, None),
        (-17.471, 6.0, 1.79631),
        (27.982, 0.3, None),
        (45.246, 3.0, 1.5186),  # 5
        (-14.504, 0.2, None),
        (19.187, 2.0, 1.51454),
        (-50.673, d8, None),
        (-18.644, 1.9, 1.80458),
        (-15.153, 5.0, None),  # 10
        (-12.749, 1.3, 1.79631),
        (-56.845, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929069A/table-3")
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
