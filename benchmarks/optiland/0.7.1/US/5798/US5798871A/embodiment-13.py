"""Zoom lens, 9 elements, 36 to 68 mm, f/3.49 to 5.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18
    1: (24.21825, 9.6206, 43.87234),
    2: (10.54825, 10.9131, 55.505042),
    3: (1.00115, 12.6165, 70.835606),
}


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (36.4521, 1.5, 1.6968),  # 1
        (15.8918, 8.3, None),
        (-44.0087, 1.1, 1.74443),
        (81.9753, 0.5, None),
        (34.01, 4.6, 1.62588),  # 5
        (-79.4645, d6, None),
        (21.0405, 4.0, 1.58913),
        (-80.0, 1.0, 1.69895),
        (278.0934, 1.0, None),
        (17.5841, 1.0, 1.7495),  # 10
        (13.4967, d11, None),
        (INF, 0.5, None),
        (19.7452, 4.0, 1.67163),
        (-111.4451, 1.0, None),
        (-49.8231, 6.0, 1.71736),  # 15
        (19.0209, 1.0, None),
        (52.0805, 4.5, 1.60717),
        (-59.7886, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798871A/embodiment-13")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
