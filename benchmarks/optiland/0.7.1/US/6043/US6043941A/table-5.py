"""Camera lens, 4 elements, 5.99 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.9, 1.48915),  # 1
    (4.053, 0.9, None),
    (INF, 2.4, 1.85504),
    (-12.349, 3.0, None),
    (INF, 2.0, None),  # 5
    (294.609, 2.3, 1.80831),
    (-4.005, 0.2, None),
    (-3.446, 0.6, 1.85504),
    (-4.917, 0.0, None),
    (INF, 4.2, 1.51825),  # 10
    (INF, 5.87757, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043941A/table-5")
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
out["bf_lens"] = None  # this program cannot calculate it
print(json.dumps(out))
