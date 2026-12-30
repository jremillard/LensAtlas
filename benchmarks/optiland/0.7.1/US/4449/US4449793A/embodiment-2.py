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
    (231.44, 15.5, 1.5182),  # 1
    (849.42, 0.41, None),
    (114.14, 9.96, 1.618),
    (54.61, 24.31, None),
    (130.46, 8.65, 1.618),  # 5
    (58.01, 17.34, None),
    (1046.19, 48.04, 1.8052),
    (-298.52, 10.0, None),
    (160.59, 8.88, 1.8052),
    (316.29, 8.5, None),  # 10
    (912.95, 20.16, 1.7725),
    (-115.67, 1.02, None),
    (-174.24, 8.01, 1.8052),
    (143.54, 10.0, None),
    (-302.19, 4.5, 1.8052),  # 15
    (932.91, 13.0, 1.7425),
    (-114.53, 20.0, None),
    (-577.66, 14.0, 1.6968),
    (-140.89, 0.6, None),
    (1035.77, 10.0, 1.6968),  # 20
    (-536.42, 151.075113, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-2")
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
