"""US12498553B2/example-1: microscope objective, 17 elements, 3.34 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.352

ROWS = [  # radius, thickness, index
    (9.674, 8.08, 1.8548),  # 1
    (-163.784, 2.35, 1.9165),
    (4.379, 2.07, None),
    (-3.696, 3.31, 1.8548),
    (10.069, 5.85, 1.8503),  # 5
    (-7.922, 0.2, None),
    (-18.433, 1.0, 1.816),
    (20.439, 5.15, 1.4388),
    (-7.252, 1.0, 1.6127),
    (-15.433, 0.2, None),  # 10
    (34.254, 1.73, 1.6129),
    (165.025, 0.2, None),
    (89.209, 5.51, 1.5691),
    (-9.945, 1.0, 1.788),
    (-22.204, 0.2, None),  # 15
    (12.905, 8.26, 1.4339),
    (-14.722, 1.75, 1.6541),
    (33.64, 0.2, None),
    (10.917, 6.96, 1.4388),
    (-15.775, 1.0, 1.6127),  # 20
    (-78.562, 0.2, None),
    (15.393, 2.85, 1.5932),
    (238.272, 0.2, None),
    (3.49, 3.99, 1.9538),
    (1.801, 0.48, 1.5182),  # 25
    (INF, 0.05, 1.5148),
    (INF, 0.17, 1.5244),
    (INF, 0.1, 1.5148),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12498553B2/example-1")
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
