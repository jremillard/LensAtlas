"""Wide-angle lens, 8 elements, 4.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.921, 0.689, 1.497),  # 1
    (5.995, 0.1, None),
    (8.011, 0.22, 1.755),
    (4.327, 0.116, None),
    (6.405, 0.324, 1.564),  # 5
    (66.198, 0.34, None),
    (-63.481, 0.22, 1.65),
    (-63.5, 0.34, None),
    (7.264, 0.22, 1.567),
    (4.216, 0.24, None),  # 10
    (6.104, 0.439, 1.544),
    (-3.922, 0.15, None),
    (-5.924, 0.285, 1.635),
    (-6.943, 0.9, None),
    (63.531, 0.226, 1.535),  # 15
    (1.7, 0.25, None),
    (INF, 0.11, 1.517),
    (INF, 0.332, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-9")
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
