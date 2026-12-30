"""Camera lens, 13 elements, 84.364 mm, f/1.837. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (79.2235, 6.2, 2.001),  # 1
    (1170.2397, 0.889, None),
    (51.6042, 6.815, 1.437),
    (-349.4146, 1.5, 1.834),
    (112.9108, 3.159, None),  # 5
    (3491.9755, 1.5, 1.56732),
    (39.3633, 9.122, None),
    (37.8437, 5.08, 1.881),
    (134.6845, 0.2, None),
    (81.031, 1.3, 1.71736),  # 10
    (23.7894, 7.64, 1.497),
    (-1512.1806, 1.484, None),
    (209.5332, 1.2, 1.61293),
    (27.2973, 5.215, None),
    (INF, 4.2, None),  # 15
    (71.1439, 2.7, 1.83481),
    (-1255.7332, 0.5, None),
    (-1519.4218, 0.8, 1.62004),
    (66.9349, 5.385, None),
    (-28.809, 1.0, 1.71736),  # 20
    (86.379, 7.301, 1.91082),
    (-41.7351, 0.2, None),
    (-13463.9676, 4.618, 2.001),
    (-79.6376, 42.294, None),
    (INF, 2.0, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645353B2/table-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
