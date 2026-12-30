"""Telephoto lens, 17 elements, 103 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17, d18, d24
    1: (INF, 2.22, 26.02, 31.12, 2.79),
    2: (218.56, 10.05, 18.18, 20.01, 13.91),
    3: (112.35, 25.86, 2.38, 1.5, 32.42),
}


def rows(d11, d17, d18, d24):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 2.65, None),  # 1
        (280.506, 3.86, 1.90366),
        (-155.521, 0.18, None),
        (90.445, 4.98, 1.618),
        (-428.051, 0.72, None),  # 5
        (-168.375, 1.76, 1.85478),
        (49.135, 0.16, None),
        (50.643, 4.33, 1.59282),
        (-3862.73, 0.16, None),
        (47.252, 3.14, 1.76385),  # 10
        (168.899, d11, None),
        (-3318.61, 1.1, 1.713),
        (37.46, 2.85, None),
        (2814.658, 1.0, 1.54814),
        (35.083, 0.5, None),  # 15
        (36.82, 2.77, 1.94595),
        (71.909, d17, None),
        (INF, d18, None),
        (118.625, 3.76, 1.76385),
        (-72.671, 0.2, None),  # 20
        (94.57, 4.31, 1.497),
        (-55.657, 0.02, None),
        (-55.917, 1.1, 1.85478),
        (-202.945, d24, None),
        (293.527, 2.05, 1.80809),  # 25
        (-142.811, 1.33, 1.83481),
        (41.657, 6.12, None),
        (40.751, 10.6, 1.53172),
        (-58.201, 1.7, 1.90366),
        (-339.901, 9.7, None),  # 30
        (-186.072, 1.91, 1.80518),
        (-86.876, 17.95, None),
        (-54.071, 1.81, 1.883),
        (389.203, 15.14, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11256062B2/example-5")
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
