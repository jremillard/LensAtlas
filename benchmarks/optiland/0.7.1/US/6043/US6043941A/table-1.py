"""Camera lens, 4 elements, 5.11 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.25  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.435, 0.9, 1.59142),  # 1
    (3.58, 1.5, None),
    (40.818, 3.0, 1.83929),
    (-11.551, 2.7, None),
    (INF, 1.8, None),  # 5
    (16.652, 2.8, 1.83962),
    (-4.436, 0.3, None),
    (-3.446, 0.8, 1.85504),
    (-5.153, 4.0, None),
    (INF, 2.1, 1.51872),  # 10
    (INF, -0.09566078, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043941A/table-1")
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
