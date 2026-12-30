"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (136.53513, 12.0, 1.6998),  # 1
    (980.12571, 0.09, None),
    (129.33447, 3.0, 1.61686),
    (31.19552, 9.79, None),
    (94.73813, 3.0, 1.64129),  # 5
    (29.10866, 50.44, None),
    (671.8296, 16.86, 1.81264),
    (-63.28762, 0.0, None),
    (INF, 41.47, None),
    (-100.8037, 3.03, 1.81264),  # 10
    (40.3069, 18.0, 1.73234),
    (-63.45385, 0.1, None),
    (705.07045, 6.07, 1.6998),
    (-133.81413, 0.1, None),
    (117.24205, 7.64, 1.6998),  # 15
    (INF, 5.0, None),
    (INF, 51.0, 1.51872),
    (INF, 10.99384, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-7")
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
