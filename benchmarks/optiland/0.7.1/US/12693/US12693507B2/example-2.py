"""US12693507B2/example-2: microscope objective, 17 elements, 3.35 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.71

ROWS = [  # radius, thickness, index
    (10.618, 1.0, 1.6638),  # 1
    (4.874, 4.45, 1.8548),
    (20.799, 1.0, 1.883),
    (5.941, 4.38, None),
    (-3.579, 3.11, 1.8061),  # 5
    (-155.535, 4.44, 1.4978),
    (-6.131, 0.2, None),
    (-14.492, 1.0, 1.7321),
    (19.624, 6.26, 1.4339),
    (-13.846, 0.65, None),  # 10
    (22.754, 8.1, 1.4339),
    (-10.896, 1.0, 1.7432),
    (-25.329, 0.2, None),
    (16.828, 8.17, 1.4339),
    (-25.009, 0.6, 1.673),  # 15
    (-94.36, 0.2, None),
    (14.741, 7.53, 1.4978),
    (-20.763, 1.0, 1.6127),
    (47.667, 1.6, 1.6638),
    (74.406, 0.2, None),  # 20
    (9.123, 3.19, 1.4978),
    (17.836, 0.2, None),
    (4.018, 4.09, 1.9538),
    (1.95, 0.71, 1.4585),
    (INF, 0.1, 1.3985),  # 25
    (INF, 0.17, 1.5244),
    (INF, 0.23, 1.3985),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12693507B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
