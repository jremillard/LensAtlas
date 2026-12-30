"""Macro lens, 14 elements, 180 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (INF, 0.28, 20.34, 34.28, 17.14, 67.665),
    2: (415.93, 10.9, 9.72, 23.81, 27.62, 67.665),
    3: (248.39, 19.08, 1.54, 5.23, 46.19, 67.665),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (260.038, 6.0, 1.51633),  # 1
        (-112.322, 0.2, None),
        (94.925, 5.61, 1.497),
        (-452.442, 2.15, None),
        (-134.846, 2.7, 1.834),  # 5
        (759.65, 0.2, None),
        (96.4, 4.5, 1.497),
        (293.895, 21.78, None),
        (57.808, 2.5, 1.84666),
        (40.674, 0.81, None),  # 10
        (48.558, 5.59, 1.60311),
        (-202.644, 2.0, None),
        (INF, d13, None),
        (-543.534, 1.8, 1.83481),
        (37.688, 3.7, None),  # 15
        (-71.688, 1.6, 1.66672),
        (34.428, 4.15, 1.84666),
        (1298.215, d18, None),
        (INF, d19, None),
        (93.163, 2.8, 1.7725),  # 20
        (-3659.44, 0.15, None),
        (75.307, 5.5, 1.713),
        (-56.399, 2.0, 1.60342),
        (43.279, d24, None),
        (INF, 11.36, None),  # 25
        (-35.806, 3.0, 1.84666),
        (-41.979, 0.15, None),
        (89.44, 4.0, 1.713),
        (1749.209, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145735B2/embodiment-1")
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["m2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m3"] = magnification(lens)
print(json.dumps(out))
