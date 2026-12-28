"""US7158310B2/table-9: microscope objective, 13 elements, 4.5 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius, thickness, index
    (6.128, 2.15, 1.738),  # 1
    (8.3897, 2.6201, None),
    (INF, 1.0, 1.61336),
    (4.7034, 3.4508, None),
    (-6.1718, 1.0, 1.51633),  # 5
    (7.5925, 4.2897, 1.43875),
    (-10.2, 0.2546, None),
    (29.6553, 4.4434, 1.43875),
    (-10.8403, 1.5, 1.61336),
    (-19.026, 0.445, None),  # 10
    (23.7385, 4.5976, 1.43875),
    (-213.8028, 0.3034, None),
    (11.0409, 5.1206, 1.43875),
    (-22.2287, 1.65, 1.61336),
    (INF, 0.7549, None),  # 15
    (12.4906, 4.0803, 1.43875),
    (-10.2384, 1.5, 1.61336),
    (12.9699, 1.5, None),
    (7.4618, 2.1594, 1.43875),
    (-24.3523, 0.144, None),  # 20
    (3.1784, 3.6194, 1.755),
    (2.7877, 0.35, None),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/table-9")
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
