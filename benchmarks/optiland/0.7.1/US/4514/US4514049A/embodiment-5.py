"""Copying lens, 6 elements, 342.12 to 322.59 mm, f/11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d7, d9, d13
    1: (638.446829, 5.19, 6.055, 6.055, 5.19, 638.446829),
    2: (704.474462, 5.55, 5.695, 5.695, 5.55, 572.430746),
    3: (801.518529, 7.472, 3.773, 3.773, 7.472, 475.363202),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (92.764, 18.821, 1.65844),  # 1
        (124.102, 9.556, None),
        (-154.438, 4.227, 1.61659),
        (168.128, d4, None),
        (3460.0, 8.65, 1.744),  # 5
        (-116.975, d6, None),
        (INF, d7, None),
        (116.975, 8.65, 1.744),
        (-3460.0, d9, None),
        (-168.128, 4.227, 1.61659),  # 10
        (154.438, 9.556, None),
        (-124.102, 18.821, 1.65844),
        (-92.764, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-5")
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
