"""Zoom lens for microfilm printers, 12 elements, 49.86 to 195.28 mm, f/5 to f/20. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d25, d27
    1: (1506.821, 4.5151, 69.9953, 48.7076, -0.07169491),
    2: (1513.322, 5.1416, 23.7738, 87.8015, -0.2005359),
    3: (1459.581, 10.5117, 2.0005, 157.9455, -0.2747188),
}


def rows(d5, d12, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (105.373, 4.27, 1.805),  # 1
        (58.56, 17.216, 1.62),
        (-227.42, 7.019, None),
        (62.3, 5.01, 1.697),
        (66.815, d5, None),  # 5
        (99.225, 3.505, 1.834),
        (37.495, 9.218, None),
        (-52.9, 3.1, 1.557),
        (47.1, 5.157, 1.847),
        (-176.13, 3.157, None),  # 10
        (-43.752, 2.822, 1.697),
        (-235.745, d12, None),
        (48.996, 4.003, 1.697),
        (-353.777, 2.806, None),
        (INF, 2.007, None),  # 15
        (45.909, 4.12, 1.557),
        (-54.42, 10.151, 1.834),
        (97.21, 4.188, None),
        (96.865, 7.206, 1.805),
        (33.79, 2.007, None),  # 20
        (-1062.755, 3.506, 1.589),
        (-62.527, 5.35, None),
        (44.17, 7.983, 1.569),
        (57.142, 3.16, 1.673),
        (128.76, d25, None),  # 25
        (INF, 3.0, 1.517),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5481405A/table-1")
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
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
