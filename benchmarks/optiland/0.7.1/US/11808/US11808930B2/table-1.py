"""US11808930B2/table-1: microscope objective, 7 elements, 24.188 mm, NA 0.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 12.599

ROWS = [  # radius, thickness, index
    (-19.284, 4.8, 1.689),  # 1
    (25.845, 5.0, 1.923),
    (503.91, 6.302, None),
    (-75.0, 5.0, 1.854),
    (47.877, 8.0, 1.713),  # 5
    (-29.419, 8.139, None),
    (79.625, 8.0, 1.594),
    (-24.927, 4.3, 1.755),
    (-98.282, 1.0, None),
    (32.856, 8.69, 1.729),  # 10
    (212.344, 35.77408, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US11808930B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[0:3], 1.0).paraxial.f2())
out["fg2"] = value(build(ROWS[3:11], 1.0).paraxial.f2())
out["fg3"] = value(build(ROWS[3:6], 1.0).paraxial.f2())
out["fg4"] = value(build(ROWS[6:9], 1.0).paraxial.f2())
out["fg5"] = value(build(ROWS[9:11], 1.0).paraxial.f2())
print(json.dumps(out))
