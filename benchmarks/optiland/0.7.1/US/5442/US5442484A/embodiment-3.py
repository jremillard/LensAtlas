"""Projection television lens with gap for a mirror, 25.01 mm F/4.5, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (146.4779, 8.9, 1.6998),  # 1
    (-9528.73, 0.1, None),
    (166.98639, 3.0, 1.61686),
    (29.32481, 6.68, None),
    (77.99256, 3.0, 1.64129),  # 5
    (30.44297, 53.83, None),
    (442.15849, 4.1, 1.81264),
    (-68.70715, 45.61, None),
    (-101.08267, 2.57, 1.81264),
    (40.44856, 13.71, 1.73234),  # 10
    (-61.0705, 0.1, None),
    (409.67064, 4.96, 1.6998),
    (-163.35741, 0.1, None),
    (95.94786, 7.84, 1.6998),
    (688.5744, 5.0, None),  # 15
    (INF, 51.0, 1.51872),
    (INF, 10.91568, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-3")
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
