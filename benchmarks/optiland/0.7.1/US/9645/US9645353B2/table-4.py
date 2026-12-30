"""Telephoto lens, 13 elements, 86.875 mm, f/1.836. Optiland 0.7.1.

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
    (75.0788, 5.559, 1.95375),  # 1
    (1114.9797, 2.071, None),
    (52.3164, 6.622, 1.437),
    (-421.8613, 1.5, 1.834),
    (126.5094, 2.901, None),  # 5
    (-1536.7588, 1.5, 1.57099),
    (40.4021, 9.372, None),
    (38.2662, 5.06, 1.881),
    (166.6929, 0.2, None),
    (106.0353, 1.3, 1.71736),  # 10
    (23.6191, 7.608, 1.497),
    (-4637.3482, 1.5, None),
    (172.3503, 1.2, 1.62004),
    (27.8605, 5.261, None),
    (INF, 4.5, None),  # 15
    (65.8975, 2.8, 1.83481),
    (-91477.3712, 0.5, None),
    (4137.3176, 1.0, 1.62004),
    (60.5074, 5.324, None),
    (-31.692, 1.0, 1.71736),  # 20
    (78.8054, 8.006, 1.95375),
    (-44.9277, 0.2, None),
    (595.3414, 5.0, 1.95375),
    (-111.2031, 40.97, None),
    (INF, 2.0, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645353B2/table-4")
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
