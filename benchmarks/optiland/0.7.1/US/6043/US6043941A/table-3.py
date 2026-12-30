"""Camera lens, 4 elements, 6.2 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.31  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.99, 0.9, 1.46618),  # 1
    (3.446, 3.1, None),
    (-147.981, 1.5, 1.85504),
    (-118.336, 3.0, None),
    (INF, 1.3, None),  # 5
    (24.438, 2.0, 1.80831),
    (-3.904, 0.1, None),
    (-3.566, 0.6, 1.85504),
    (-5.684, 0.0, None),
    (INF, 4.2, 1.51825),  # 10
    (INF, 5.602393, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043941A/table-3")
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
