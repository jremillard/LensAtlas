"""Camera lens, 12 elements, 294 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (70.6476, 8.8, 1.4645),  # 1
    (823.9635, 0.1, None),
    (81.1328, 9.8, 1.49782),
    (-265.3947, 2.1, None),
    (-232.0774, 3.1, 1.7495),  # 5
    (335.5017, 17.7, None),
    (57.0005, 2.4, 1.6935),
    (26.0214, 11.2, 1.49782),
    (104.3768, 11.06595, None),
    (INF, 3.5, 1.75692),  # 10
    (-57.4529, 1.5, 1.64),
    (40.283, 4.9, None),
    (-1346.3912, 3.2, 1.54814),
    (-52.6093, 1.5, 1.7481),
    (143.8299, 10.52519, None),  # 15
    (144.3037, 4.0, 1.4645),
    (-59.8882, 1.8, None),
    (-44.1039, 5.5, 1.80458),
    (-201.3022, 4.8, None),
    (-791.2906, 3.5, 1.69911),  # 20
    (-57.5793, 10.0, None),
    (INF, 23.0, None),
    (INF, 2.0, 1.5168),
    (INF, 83.9589, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646779A/embodiment-1")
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
