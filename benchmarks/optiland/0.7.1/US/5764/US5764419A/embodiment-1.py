"""Zoom projection lens, 14 elements, 106 to 214 mm. Optiland 0.7.1.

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
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d5, d10, d12
    1: (3.43, 40.92, 3.3),
    2: (42.94, 2.78, 1.93),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (202.604, 4.0, 1.80518),  # 1
        (114.6, 12.5, 1.5168),
        (-1845.349, 0.2, None),
        (101.182, 11.0, 1.5168),
        (1191.436, d5, None),  # 5
        (358.778, 3.0, 1.7725),
        (59.052, 30.0, None),
        (-76.082, 3.0, 1.5891),
        (83.466, 7.0, 1.80518),
        (-16832.776, d10, None),  # 10
        (-139.625, 2.0, 1.5168),
        (466.177, d12, None),
        (215.18, 5.0, 1.6477),
        (-110.333, 0.2, None),
        (40.69, 7.0, 1.5407),  # 15
        (-290.06, 3.2, 1.8061),
        (44.492, 122.3, None),
        (-1191.86, 14.0, 1.497),
        (-130.847, 0.2, None),
        (555.052, 16.0, 1.497),  # 20
        (-177.528, 0.3, None),
        (197.911, 20.0, 1.497),
        (-197.898, 4.0, 1.7569),
        (554.833, 20.9, None),
        (INF, 110.0, 1.5168),  # 25
        (INF, 185.0, 1.5152),
        (INF, 23.816, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764419A/embodiment-1")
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
