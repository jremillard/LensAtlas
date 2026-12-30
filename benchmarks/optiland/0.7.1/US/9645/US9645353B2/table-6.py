"""Camera lens, 13 elements, 82.6 mm. Optiland 0.7.1.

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
    (67.7293, 6.148, 2.001),  # 1
    (388.3279, 0.94, None),
    (52.3968, 6.694, 1.497),
    (-1410.329, 1.5, 1.834),
    (90.6135, 3.18, None),  # 5
    (713.799, 1.48, 1.73985),
    (39.3695, 8.385, None),
    (38.9587, 4.93, 1.881),
    (114.7385, 0.2, None),
    (48.0249, 1.28, 1.71736),  # 10
    (23.1269, 7.56, 1.497),
    (-1336.7107, 1.628, None),
    (245.1992, 1.18, 1.61293),
    (26.1768, 5.15, None),
    (INF, 4.15, None),  # 15
    (71.2071, 2.66, 1.78066),
    (-1862.3061, 0.54, None),
    (1476.2696, 0.84, 1.62004),
    (63.6204, 5.477, None),
    (-26.3232, 1.0, 1.71736),  # 20
    (88.4941, 7.233, 1.91082),
    (-38.0813, 0.2, None),
    (654.2754, 4.43, 2.001),
    (-87.5721, 41.568, None),
    (INF, 2.0, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645353B2/table-6")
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
