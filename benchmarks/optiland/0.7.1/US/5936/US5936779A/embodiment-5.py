"""Camera lens, 12 elements, 45.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (50.9877, 5.173, 1.71615),  # 1
    (-205.7361, 0.15, None),
    (20.3772, 2.383, 1.48915),
    (14.0173, 6.356, None),
    (-33.6415, 2.0, 1.67158),  # 5
    (33.6153, 2.043, None),
    (-157.4995, 5.285, 1.48915),
    (22.5607, 3.5, 1.85504),
    (-1646.0575, 2.128, None),
    (INF, 3.293, None),  # 10
    (-201.9275, 7.545, 1.48915),
    (-15.4999, 3.599, 1.63004),
    (-35.4231, 12.161, None),
    (-40.3079, 2.699, 1.80642),
    (72.6733, 6.959, 1.48915),  # 15
    (-29.2135, 9.567, None),
    (116.5068, 9.854, 1.48915),
    (-29.9762, 2.0, 1.54212),
    (-50.0229, 1.35, None),
    (74.0591, 4.0, 1.48915),  # 20
    (-658.6796, 1.8, None),
    (INF, 2.0, 1.51825),
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),
    (INF, 4.0, None),  # 25
    (INF, 55.0, 1.58566),
    (INF, 1.0, None),
    (INF, 10.0, 1.51825),
    (INF, 1.130524, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-5")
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
