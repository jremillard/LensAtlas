"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (217.54, 16.0, 1.5168),  # 1
    (871.54, 0.41, None),
    (122.0, 9.83, 1.6204),
    (54.4, 24.0, None),
    (125.98, 8.57, 1.6204),  # 5
    (55.51, 16.88, None),
    (327.89, 49.12, 1.7618),
    (-355.46, 10.0, None),
    (597.62, 9.22, 1.8052),
    (1232.92, 8.0, None),  # 10
    (274.02, 20.15, 1.805),
    (-113.99, 1.02, None),
    (-190.47, 7.72, 1.8052),
    (130.2, 12.0, None),
    (-173.74, 8.6, 1.6968),  # 15
    (-106.87, 0.41, None),
    (-190.96, 5.0, 1.8052),
    (-2780.97, 14.5, 1.7425),
    (-126.31, 12.0, None),
    (487.45, 17.5, 1.6968),  # 20
    (-234.07, 151.084942, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-1")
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
