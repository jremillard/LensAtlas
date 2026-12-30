"""Camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (2134.43, 13.5, 1.6935),  # 1
    (-2066.01, 0.52, None),
    (131.97, 6.0, 1.5168),
    (56.0, 12.0, None),
    (121.73, 6.0, 1.5168),  # 5
    (53.51, 30.72, None),
    (98.13, 31.77, 1.6975),
    (-110.52, 9.41, 1.5176),
    (-338.65, 14.5, None),
    (-315.46, 10.97, 1.6676),  # 10
    (-84.17, 8.6, None),
    (-65.53, 10.65, 1.8052),
    (228.02, 5.3, None),
    (-261.01, 11.0, 1.757),
    (-71.1, 0.52, None),  # 15
    (1231.72, 13.0, 1.705),
    (-139.66, 128.7753, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258985A/embodiment-3")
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
