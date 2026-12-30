"""Zoom lens, 8 elements, 28.807 to 53.484 mm, f/3.6 to 6.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (13.7672, 7.796674),
    2: (8.3752, 19.592118),
    3: (3.4752, 39.492945),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (197.859, 2.0, 1.5186),  # 1
        (19.388, 7.0, None),
        (24.521, 3.0, 1.54814),
        (136.978, 0.3, None),
        (13.789, 2.7, 1.51823),  # 5
        (31.717, 2.7, None),
        (-15.651, 2.5, 1.834),
        (17.163, 4.3, 1.51835),
        (-12.474, 0.2, None),
        (24.89, 2.0, 1.6172),  # 10
        (-47.535, d11, None),
        (-18.716, 1.9, 1.80458),
        (-15.044, 5.0, None),
        (-12.495, 1.3, 1.79631),
        (-54.769, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-5")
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
