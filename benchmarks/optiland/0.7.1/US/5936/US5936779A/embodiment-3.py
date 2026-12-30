"""Camera lens, 11 elements, 44.957 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (72.6162, 4.586, 1.71615),  # 1
    (-138.6868, 0.15, None),
    (20.0956, 3.331, 1.48915),
    (13.9215, 5.614, None),
    (-31.0884, 2.0, 1.67158),  # 5
    (34.9125, 1.948, None),
    (-129.1819, 6.858, 1.48915),
    (44.4328, 0.15, None),
    (35.8694, 3.5, 1.85504),
    (-73.6689, 1.615, None),  # 10
    (INF, 3.536, None),
    (-48.1616, 5.0, 1.48915),
    (-15.3531, 4.2, 1.63004),
    (-27.5447, 15.364, None),
    (-41.7757, 1.881, 1.80642),  # 15
    (43.6274, 7.121, 1.48915),
    (-34.3345, 10.621, None),
    (122.8957, 8.326, 1.49845),
    (-43.7022, 2.35, None),
    (86.4061, 4.0, 1.48915),  # 20
    (-515.6981, 1.701, None),
    (INF, 2.0, 1.51825),
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),
    (INF, 4.0, None),  # 25
    (INF, 55.0, 1.58566),
    (INF, 1.0, None),
    (INF, 10.0, 1.51825),
    (INF, 1.140637, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-3")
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
