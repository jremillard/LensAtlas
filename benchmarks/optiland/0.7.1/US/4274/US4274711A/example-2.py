"""Telephoto lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.2262, 9.3, 1.5687),  # 1
    (-191.1157, 3.557, None),
    (-116.342, 1.586, 1.7282),
    (-1359.9035, 0.107, None),
    (47.7816, 6.395, 1.5687),  # 5
    (93.2662, 0.133, None),
    (27.6468, 11.352, 1.5163),
    (127.9306, 8.407, None),
    (134.5698, 1.612, 1.6727),
    (15.9485, 18.014, None),  # 10
    (35.3386, 2.691, 1.8052),
    (67.7565, 33.235716, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4274711A/example-2")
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
