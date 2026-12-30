"""Zoom lens, 6 elements, 32.423 to 77.6 mm, f/4.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14
    1: (INF, 30.15666, 41.43898),
    2: (INF, 14.92778, 50.5008),
    3: (INF, 0.99974, 68.36552),
    4: (1025.0838, 32.95758, 41.43941),
    5: (1445.0841, 16.94444, 50.50122),
    6: (2273.0828, 2.29914, 68.36594),
    7: (449.2492, 36.15666, 41.44092),
    8: (449.2492, 20.92778, 50.50454),
    9: (449.2492, 6.99974, 68.37454),
}


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (309.1941, 1.6, 1.620409),  # 1
        (20.5712, 6.6, None),
        (23.1461, 2.5, 1.68893),
        (31.9213, d4, None),
        (21.0311, 3.5, 1.5168),  # 5
        (-80.1103, 0.1, None),
        (16.678, 3.0, 1.48749),
        (64.7388, 1.0, None),
        (INF, 1.0, None),
        (-68.8344, 3.25, 1.71736),  # 10
        (14.7456, 1.5, None),
        (98.6534, 2.0, 1.74),
        (-44.2911, 3.0, None),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452730B2/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
out["m_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
out["m_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
out["m_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
out["m_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
out["m_8"] = magnification(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
out["m_9"] = magnification(lens)
print(json.dumps(out))
