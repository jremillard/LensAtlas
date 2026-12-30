"""Telephoto lens, 15 elements, 584.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d17, d22
    1: (INF, 42.45, 2.0, 87.86),
    2: (704.64, 14.73, 97.75, 19.83),
}


def rows(d14, d17, d22):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (295.87, 15.32, 1.53172),  # 1
        (-820.777, 80.0, None),
        (162.65, 18.67, 1.43387),
        (-267.983, 0.3, None),
        (-274.338, 4.45, 1.738),  # 5
        (265.772, 15.34, None),
        (101.909, 14.7, 1.43387),
        (502.413, 1.0, None),
        (70.098, 5.3, 1.6134),
        (64.206, 47.22, None),  # 10
        (117.719, 7.15, 1.89286),
        (-1287.475, 2.4, 1.90366),
        (66.627, 7.54, None),
        (INF, d14, None),
        (81.657, 1.9, 1.85478),  # 15
        (64.825, 7.48, 1.72916),
        (459.45, d17, None),
        (99.099, 4.26, 1.74077),
        (-252.439, 1.62, 1.83481),
        (71.825, 2.04, None),  # 20
        (1875.835, 1.57, 1.72916),
        (71.309, d22, None),
        (503.096, 2.0, 1.8081),
        (105.318, 5.17, None),
        (111.733, 8.06, 1.738),  # 25
        (-104.506, 2.5, 1.92286),
        (-128.715, 87.97, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307394B2/embodiment-1")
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
print(json.dumps(out))
