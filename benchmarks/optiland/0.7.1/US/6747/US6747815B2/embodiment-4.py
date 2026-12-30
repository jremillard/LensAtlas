"""Camera lens, 18 elements, 8.29 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (42.98, 2.0, 1.8348),  # 1
    (24.65, 5.31, None),
    (107.63, 1.9, 1.804),
    (38.17, 3.03, None),
    (218.66, 1.8, 1.80099),  # 5
    (86.38, 2.23, None),
    (-215.81, 1.8, 1.80609),
    (120.99, 3.8, None),
    (-195.99, 5.33, 1.80439),
    (-33.87, 5.61, None),  # 10
    (-1228.63, 1.7, 1.497),
    (27.92, 11.0, None),
    (175.03, 7.95, 1.54072),
    (-16.07, 1.5, 1.497),
    (-111.25, 28.71, None),  # 15
    (-32.69, 1.44, 1.8348),
    (23.54, 4.81, 1.6668),
    (-35.97, 4.69, None),
    (INF, 22.67, None),
    (73.81, 7.4, 1.48749),  # 20
    (-44.44, 0.17, None),
    (200.77, 1.3, 1.88299),
    (31.11, 7.6, 1.497),
    (-111.57, 0.95, None),
    (90.56, 1.3, 1.88299),  # 25
    (41.62, 5.75, 1.497),
    (-138.61, 0.12, None),
    (37.26, 6.03, 1.497),
    (-154.08, 5.0, None),
    (INF, 33.0, 1.60859),  # 30
    (INF, 13.2, 1.5168),
    (INF, 4.998123, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747815B2/embodiment-4")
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
