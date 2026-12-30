"""Zoom lens, 11 elements, -20.409 to 9.3148 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 0.3688  # of the object

POSITIONS = {  # d12, d15, d18, d29
    1: (3.968, 2.19, 17.456, 0.8923613),
    2: (0.714, 10.848, 12.052, 0.8910202),
    3: (4.05, 16.246, 3.318, 0.8860197),
}


def rows(d12, d15, d18, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (INF, 0.6146, 1.51633),  # 1
        (INF, 1.524, None),
        (-74.6155, 1.2293, 1.51823),
        (-4.0566, 0.3811, None),
        (7.0093, 1.3522, 1.6223),  # 5
        (-7.0093, 0.6761, None),
        (-8.8766, 1.0941, 1.74),
        (2.9552, 2.2373, 1.53256),
        (-11.8071, 2.9134, None),
        (-23.0488, 1.8193, 1.53256),  # 10
        (-6.8864, 0.6023, None),
        (INF, d12, None),
        (19.9781, 4.7819, 1.51633),
        (-19.9781, 2.4585, 1.5927),
        (INF, d15, None),  # 15
        (-66.817, 1.2293, 1.6968),
        (5.0867, 1.8439, 1.834),
        (9.5182, d18, None),
        (47.2753, 3.0732, 1.6968),
        (-7.0683, 1.2293, 1.834),  # 20
        (-15.1938, 6.8839, None),
        (INF, 21.5121, 1.54869),
        (INF, 0.7376, None),
        (INF, 1.9668, 1.514),
        (INF, 0.0615, None),  # 25
        (INF, 1.2293, 1.52287),
        (INF, 13.1827, None),
        (INF, 0.4917, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5276760A/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
out["f_III"] = focal_length(build(table[15:18]))
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
