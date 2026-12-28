"""US7245425B2/table-10: microscope objective, 10 elements, 10 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 13

ROWS = [  # radius, thickness, index
    (-13.51, 1.7, 1.6133),  # 1
    (18.48, 5.5, 1.8052),
    (-42.003, 11.05, None),
    (-218.7, 1.8, 1.6133),
    (18.46, 9.0, 1.4978),  # 5
    (-13.67, 2.0, 1.8466),
    (-24.04, 0.1, None),
    (23.34, 8.4, 1.4978),
    (-19.29, 1.8, 1.6133),
    (37.996, 4.3, 1.569),  # 10
    (-37.996, 0.2, None),
    (14.498, 4.2, 1.6204),
    (22.997, 0.1, None),
    (9.4004, 6.5, 1.804),
    (7.8, 5.1, None),  # 15
    (INF, 0.17, 1.523),
    (INF, -0.00389, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7245425B2/table-10")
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
