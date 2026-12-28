"""US12693507B2/table-3: microscope objective, 17 elements, 3.33 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.658

ROWS = [  # radius, thickness, index
    (8.575, 5.0, 1.8548),  # 1
    (-11.123, 1.0, 1.7558),
    (9.741, 0.4, None),
    (20.0, 0.9, 1.7),
    (5.314, 2.82, None),  # 5
    (-3.661, 6.84, 1.8503),
    (-50.673, 4.32, 1.4343),
    (-7.227, 0.2, None),
    (-31.936, 1.0, 1.7321),
    (18.502, 4.11, 1.4343),  # 10
    (-19.684, 0.9, None),
    (19.992, 7.56, 1.4339),
    (-10.837, 1.0, 1.7432),
    (-32.209, 0.2, None),
    (82.523, 2.24, 1.795),  # 15
    (-150.0, 0.2, None),
    (14.842, 7.79, 1.4339),
    (-20.427, 0.6, 1.673),
    (42.665, 0.2, None),
    (14.801, 7.56, 1.4978),  # 20
    (-14.586, 0.95, 1.553),
    (-52.128, 0.2, None),
    (6.865, 3.35, 1.4978),
    (9.331, 0.15, None),
    (3.764, 3.57, 1.9538),  # 25
    (1.981, 0.7, 1.4585),
    (INF, 0.1, 1.3985),
    (INF, 0.17, 1.5244),
    (INF, 0.23, 1.3985),
    (INF, -0.00485, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12693507B2/table-3")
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
