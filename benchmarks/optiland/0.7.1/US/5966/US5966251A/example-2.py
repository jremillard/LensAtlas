"""Camera lens, 4 elements, 7 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.3, None),  # 1
    (4.003, 2.7, 1.83962),
    (-4.836, 0.1, None),
    (-3.775, 0.6, 1.76858),
    (3.338, 0.2, None),  # 5
    (13.383, 2.4, 1.83962),
    (-4.276, 0.2, None),
    (-3.201, 0.6, 1.51978),
    (-7.23, 0.1, None),
    (INF, 1.0, 1.51825),  # 10
    (INF, 1.830372, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5966251A/example-2")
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
