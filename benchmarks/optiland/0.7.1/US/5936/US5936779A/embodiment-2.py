"""Camera lens, 12 elements, 45.06 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (64.2609, 4.764, 1.71615),  # 1
    (-125.1618, 0.15, None),
    (19.8663, 2.502, 1.48915),
    (13.5083, 5.441, None),
    (-29.2844, 2.0, 1.67158),  # 5
    (37.5423, 1.915, None),
    (-149.5157, 4.818, 1.48915),
    (38.7128, 0.15, None),
    (30.568, 3.5, 1.85504),
    (-84.1974, 1.694, None),  # 10
    (INF, 3.791, None),
    (-35.5927, 7.268, 1.48915),
    (-14.0205, 2.0, 1.63004),
    (-25.879, 12.502, None),
    (-39.1822, 3.65, 1.80642),  # 15
    (65.3397, 7.151, 1.48915),
    (-29.9939, 8.891, None),
    (94.2482, 11.336, 1.48915),
    (-26.0615, 2.35, 1.54212),
    (-50.0229, 2.0, None),  # 20
    (81.4808, 4.179, 1.48915),
    (-659.6414, 1.8, None),
    (INF, 2.0, 1.51825),
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),  # 25
    (INF, 4.0, None),
    (INF, 55.0, 1.58566),
    (INF, 1.0, None),
    (INF, 10.0, 1.51825),
    (INF, 1.123961, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-2")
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
