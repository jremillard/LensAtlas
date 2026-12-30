"""Camera lens, 8 elements, 54.999 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (45.76, 5.447, 1.804),  # 1
    (121.9316, 0.1, None),
    (29.3923, 5.7784, 1.741),
    (58.6074, 1.3992, None),
    (129.0872, 2.7831, 1.68893),  # 5
    (20.7811, 7.0996, None),
    (INF, 5.2572, None),
    (-29.0337, 2.0, 1.60323),
    (-174.2021, 4.2529, 1.6968),
    (-39.7244, 0.1546, None),  # 10
    (34.775, 7.5774, 1.497),
    (-71.6423, 5.5579, None),
    (119.0206, 11.6665, 1.497),
    (-184.8317, 12.9261, None),
    (-21.3238, 2.0, 1.56883),  # 15
    (-57.5286, 7.023446, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-1")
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
