"""Camera lens, 10 elements, 44.962 mm, f/2.8. Optiland 0.7.1.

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
    (-516.0167, 3.826, 1.7762),  # 1
    (-64.5429, 0.15, None),
    (24.4437, 4.5, 1.48915),
    (15.7543, 5.072, None),
    (-24.2995, 6.466, 1.69417),  # 5
    (33.8817, 2.236, None),
    (41.2966, 4.5, 1.85504),
    (-42.8563, 1.104, None),
    (INF, 4.57, None),
    (-25.4911, 5.0, 1.48915),  # 10
    (-13.9304, 4.2, 1.64419),
    (-21.6077, 15.673, None),
    (-36.9119, 3.65, 1.80642),
    (50.6337, 8.314, 1.48915),
    (-35.2407, 8.788, None),  # 15
    (140.4621, 8.0, 1.49845),
    (-46.4675, 1.5, None),
    (71.7081, 4.5, 1.48915),
    (-5047.8462, 1.8, None),
    (INF, 2.0, 1.51825),  # 20
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),
    (INF, 4.0, None),
    (INF, 55.0, 1.58566),
    (INF, 1.0, None),  # 25
    (INF, 10.0, 1.51825),
    (INF, 1.141522, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-7")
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
