"""Camera lens, 8 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-1603.62, 13.5, 1.6935),  # 1
    (-702.33, 0.52, None),
    (104.85, 6.0, 1.5168),
    (54.7, 12.0, None),
    (102.95, 6.0, 1.5168),  # 5
    (51.73, 30.72, None),
    (128.36, 40.0, 1.8061),
    (-297.73, 14.5, None),
    (-233.61, 10.97, 1.7725),
    (-84.12, 8.6, None),  # 10
    (-79.66, 10.65, 1.8052),
    (191.7, 7.0, None),
    (-291.2, 12.0, 1.7725),
    (-85.05, 0.52, None),
    (1349.13, 13.04, 1.6968),  # 15
    (-121.66, 128.810817, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258985A/embodiment-2")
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
