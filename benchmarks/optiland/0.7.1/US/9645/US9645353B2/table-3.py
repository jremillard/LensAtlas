"""Camera lens, 13 elements, 85.959 mm, f/1.838. Optiland 0.7.1.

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
    (72.035, 5.488, 1.95375),  # 1
    (728.5398, 0.2, None),
    (49.2221, 7.366, 1.437),
    (-341.0822, 1.5, 1.834),
    (107.6632, 2.435, None),  # 5
    (444.3058, 1.5, 1.5168),
    (35.7914, 10.603, None),
    (38.3849, 5.977, 1.881),
    (13231.0876, 0.2, None),
    (647.1575, 1.3, 1.71736),  # 10
    (24.607, 6.742, 1.497),
    (315.6135, 1.491, None),
    (113.5779, 1.2, 1.64769),
    (27.7768, 5.158, None),
    (INF, 4.5, None),  # 15
    (68.8655, 2.971, 1.881),
    (7309.6063, 0.5, None),
    (853.4621, 1.0, 1.6727),
    (63.6967, 4.448, None),
    (-39.5793, 1.0, 1.69895),  # 20
    (56.9319, 10.5, 1.95375),
    (-57.3431, 0.2, None),
    (678.7679, 5.0, 1.95375),
    (-126.0257, 39.3517, None),
    (INF, 2.0, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645353B2/table-3")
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
