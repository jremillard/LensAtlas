"""Camera lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (503.02, 12.0, 1.7106),  # 1
    (8000.0, 0.49, None),
    (129.68, 4.5, 1.5168),
    (47.32, 24.0, None),
    (107.68, 4.5, 1.5168),  # 5
    (48.74, 20.34, None),
    (102.15, 26.43, 1.7755),
    (595.24, 14.5, None),
    (661.38, 7.97, 1.7425),
    (-157.21, 8.6, None),  # 10
    (-146.67, 10.65, 1.8052),
    (180.86, 5.0, None),
    (-393.08, 9.5, 1.6214),
    (-66.72, 0.49, None),
    (-726.22, 7.9, 1.6583),  # 15
    (-116.36, 149.613005, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4286847A/embodiment-2")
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
