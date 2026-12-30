"""Camera lens, 18 elements, 35.8 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (55.908, 1.2, 1.84666),  # 1
    (35.502, 6.5, 1.497),
    (19520.916, 0.1, None),
    (33.441, 5.8, 1.497),
    (605.665, 1.0, None),  # 5
    (390.909, 2.75, 1.84666),
    (-33.753, 0.9, 1.73947),
    (78.878, 1.721, None),
    (107.012, 0.9, 1.82875),
    (15.47, 1.989, 1.94595),  # 10
    (24.369, 3.574, None),
    (-24.139, 0.9, 1.90265),
    (134.545, 12.369, None),
    (81.729, 3.047, 1.7725),
    (-28.356, 3.257, None),  # 15
    (-21.0, 0.9, 1.84666),
    (-33.468, 9.047, None),
    (INF, 1.0, None),
    (21.902, 3.583, 1.71575),
    (-56.302, 0.1, None),  # 20
    (32.37, 3.067, 1.497),
    (-23.633, 0.9, 1.84666),
    (59.851, 3.347, None),
    (-62.004, 2.621, 1.84666),
    (-14.192, 0.9, 1.72342),  # 25
    (23.901, 1.952, None),
    (36.585, 2.382, 1.73753),
    (-51.229, 8.521, None),
    (-13.522, 0.95, 1.90265),
    (-32.683, 3.5254, None),  # 30
    (30.872, 2.996, 1.7115),
    (-410.456, 11.0, None),
    (INF, 4.2, 1.5168),
    (INF, 1.0, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947791B2/table-1")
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
