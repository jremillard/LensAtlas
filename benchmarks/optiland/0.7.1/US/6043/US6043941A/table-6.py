"""Camera lens, 4 elements, 6.1 mm, f/2.79. Optiland 0.7.1.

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
    (8.033, 2.1, 1.84224),  # 1
    (3.548, 1.2, None),
    (-987.27, 1.5, 1.85504),
    (-26.373, 3.4, None),
    (INF, 2.2, None),  # 5
    (25.892, 2.0, 1.80831),
    (-4.003, 0.2, None),
    (-3.495, 0.6, 1.85504),
    (-5.249, 0.0, None),
    (INF, 4.2, 1.51825),  # 10
    (INF, 6.110866, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043941A/table-6")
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
