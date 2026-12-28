"""US7869132B2/table-7: microscope objective, 13 elements, 7.194 mm, NA 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.1074

ROWS = [  # radius, thickness, index
    (26.9715, 3.8, 1.673),  # 1
    (-74.4613, 7.1445, None),
    (23.2465, 2.2, 1.6134),
    (9.2881, 4.1814, None),
    (-6.1579, 2.1621, 1.741),  # 5
    (33.5963, 10.2751, 1.497),
    (-10.0655, 0.9043, None),
    (26.8938, 1.9, 1.741),
    (11.0022, 9.8737, 1.43875),
    (-13.6682, 1.9, 1.6134),  # 10
    (-54.4017, 0.6008, None),
    (19.0013, 5.3738, 1.43875),
    (INF, 2.1, 1.673),
    (13.6493, 7.9915, 1.497),
    (-33.8822, 0.3797, None),  # 15
    (17.9499, 5.0, 1.56907),
    (-74.2279, 0.8371, None),
    (7.0187, 6.3714, 1.7725),
    (5.2326, 0.92, 1.45852),
    (INF, 1.7506, 1.33422),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7869132B2/table-7")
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
