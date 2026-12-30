"""Fast objective of great length, f = 87.51 mm, F/1.86, with glass blocks between its two groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 99.97, None),  # 1
    (127.72, 17.3, 1.62),
    (-190.41, 1.2, None),
    (-137.74, 6.0, 1.79),
    (-325.46, 41.0, None),  # 5
    (INF, 34.0, 1.52),
    (INF, 34.0, 1.52),
    (INF, 0.5, None),
    (57.05, 11.0, 1.69),
    (229.58, 0.5, None),  # 10
    (46.81, 12.0, 1.69),
    (204.62, 7.7, 1.77),
    (24.58, 4.0, None),
    (36.91, 9.3, 1.69),
    (-100.0, 2.4, None),  # 15
    (-56.03, 2.3, 1.58),
    (56.84, 5.4, None),
    (INF, 3.2, 1.49),
    (INF, 0.2, None),
    (INF, 0.9, 1.51),  # 20
    (INF, 0.03, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815834A/embodiment-1")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
