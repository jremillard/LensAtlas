"""Wide-angle lens, 8 elements, 4.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.97, 0.748, 1.497),  # 1
    (6.51, 0.1, None),
    (7.685, 0.21, 1.755),
    (5.137, 0.22, None),
    (33.136, 0.21, 1.517),  # 5
    (31.079, 0.1, None),
    (7.665, 0.304, 1.744),
    (15.263, 0.399, None),
    (7.033, 0.238, 1.567),
    (4.547, 0.253, None),  # 10
    (6.013, 0.491, 1.544),
    (-3.869, 0.157, None),
    (-7.049, 0.21, 1.635),
    (-14.417, 0.945, None),
    (50.007, 0.38, 1.535),  # 15
    (1.78, 0.25, None),
    (INF, 0.11, 1.517),
    (INF, 0.175, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-10")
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
