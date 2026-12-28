"""US12498553B2/table-4: microscope objective, 17 elements, 3.32 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.296

ROWS = [  # radius, thickness, index
    (7.944, 5.67, 1.8548),  # 1
    (140.078, 1.7, 1.9165),
    (4.355, 3.72, None),
    (-3.733, 4.95, 1.8548),
    (97.965, 5.41, 1.788),  # 5
    (-8.628, 0.2, None),
    (-21.613, 1.44, 1.816),
    (-407.881, 5.17, 1.4388),
    (-8.768, 0.85, 1.6127),
    (-13.721, 0.2, None),  # 10
    (88.353, 5.75, 1.5691),
    (-10.681, 0.85, 1.788),
    (-86.174, 0.2, None),
    (32.984, 2.0, 1.7558),
    (150.0, 0.2, None),  # 15
    (14.005, 8.21, 1.4339),
    (-15.708, 0.85, 1.6541),
    (50.111, 0.2, None),
    (11.034, 7.0, 1.4388),
    (-20.636, 1.0, 1.6127),  # 20
    (106.359, 0.2, None),
    (10.543, 3.31, 1.5932),
    (48.28, 0.2, None),
    (3.613, 3.94, 1.9538),
    (1.609, 0.5, 1.5182),  # 25
    (INF, 0.05, 1.5148),
    (INF, 0.17, 1.5244),
    (INF, 0.1, 1.5148),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12498553B2/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
