"""Camera lens, 7 elements, 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.14, 1.4, 1.5168),  # 1
    (9.852, 2.6, None),
    (13.541, 4.2, 1.79668),
    (-1960.755, 1.2, 1.6727),
    (16.374, 5.75, None),  # 5
    (38.906, 4.2, 1.79668),
    (-9.9, 1.2, 1.6727),
    (39.474, 1.4, None),
    (-56.315, 3.0, 1.7495),
    (-15.623, 2.3, None),  # 10
    (-10.487, 1.4, 1.53172),
    (-22.411, 20.87, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-6")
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
