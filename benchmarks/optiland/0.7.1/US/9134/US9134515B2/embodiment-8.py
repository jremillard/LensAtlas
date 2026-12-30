"""Camera lens, 16 elements, 65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (INF, 1.14, 14.18, 23.98, 2.15, 38.188541),
    2: (128.74, 6.33, 1.5, 14.5, 9.64, 47.618541),
    3: (63.88, 13.24, 1.0, 1.0, 26.71, 37.788541),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (47.133, 1.39, 1.6935),  # 1
        (26.771, 6.79, None),
        (123.853, 3.34, 1.8061),
        (-187.164, 0.39, None),
        (45.014, 0.74, 1.84666),  # 5
        (27.353, 7.39, 1.72916),
        (-83.067, 1.14, None),
        (-107.883, 0.73, 1.72047),
        (42.976, 0.0, None),
        (42.976, 1.76, 1.84666),  # 10
        (116.073, 1.86, None),
        (-337.329, 1.0, 1.84666),
        (-309.249, d13, None),
        (-252.84, 1.23, 1.804),
        (33.677, 4.14, None),  # 15
        (-28.209, 1.25, 1.64769),
        (36.175, 6.53, 1.85026),
        (-31.782, d18, None),
        (INF, d19, None),
        (86.014, 4.77, 1.6516),  # 20
        (-50.917, 0.13, None),
        (72.983, 5.9, 1.63854),
        (-37.418, 1.98, 1.84666),
        (1317.513, d24, None),
        (-131.534, 1.1, 1.72916),  # 25
        (24.139, 3.52, 1.7552),
        (35.111, 3.53, None),
        (39.172, 4.83, 1.58313),
        (465.119, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134515B2/embodiment-8")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
