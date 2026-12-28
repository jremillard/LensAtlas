"""US7869132B2/table-1: microscope objective, 13 elements, 7.1838 mm, NA 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.086

ROWS = [  # radius, thickness, index
    (12.2826, 2.8, 1.673),  # 1
    (18.6412, 8.2967, None),
    (15.3052, 2.2, 1.6134),
    (8.0008, 5.7728, None),
    (-6.0773, 2.1621, 1.741),  # 5
    (-35.2043, 10.0246, 1.497),
    (-10.9415, 0.27, None),
    (21.88, 1.9, 1.741),
    (12.6287, 9.6635, 1.43875),
    (-13.7154, 1.9, 1.673),  # 10
    (-43.9925, 0.5919, None),
    (17.894, 9.0, 1.43875),
    (-15.1716, 1.9, 1.673),
    (-126.6562, 4.0, 1.497),
    (-24.2042, 1.1825, None),  # 15
    (13.6341, 3.6, 1.56907),
    (36.5263, 0.477, None),
    (6.8605, 5.7088, 1.7725),
    (5.9903, 1.15, 1.45852),
    (INF, 1.7293, 1.33422),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7869132B2/table-1")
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
