"""Camera lens, 11 elements, 294 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d9, d14, d20
    1: (INF, 34.6628, 5.134, 15.8406, 113.42931),
    2: (2228.5485, 34.6628, 16.0229, 4.9517, 113.428988),
}


def rows(d6, d9, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (117.124, 14.4, 1.49782),  # 1
        (9945.0, 0.3, None),
        (121.736, 16.8, 1.49782),
        (-410.068, 4.1, None),
        (-335.183, 4.7, 1.7495),  # 5
        (480.374, d6, None),
        (105.825, 3.5, 1.6968),
        (35.452, 14.4, 1.59319),
        (180.758, d9, None),
        (-9945.0, 6.6, 1.80384),  # 10
        (-80.453, 2.3, 1.58913),
        (119.561, 5.1, None),
        (-172.119, 2.3, 1.67025),
        (65.626, d14, None),
        (153.713, 7.6, 1.49782),  # 15
        (-70.534, 2.5, None),
        (-54.182, 2.3, 1.80458),
        (-174.411, 9.4, None),
        (-280.977, 5.4, 1.74),
        (-67.273, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
