"""US12174359B2/table-3: microscope objective, 10 elements, 9.75 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 15.6

ROWS = [  # radius, thickness, index
    (18.357, 1.0, 1.737),  # 1
    (8.641, 4.5, 1.795),
    (12.46, 8.5, None),
    (-8.616, 1.1, 1.658),
    (86.078, 5.565, 1.487),  # 5
    (-13.7545, 0.15, None),
    (71.215, 6.46, 1.439),
    (-18.24, 0.15, None),
    (24.881, 8.079, 1.435),
    (-17.904, 1.0, 1.792),  # 10
    (94.176, 4.623, 1.435),
    (-25.682, 0.2, None),
    (14.747, 11.636, 1.46),
    (152.41, 0.2, None),
    (9.164, 8.2, 1.839),  # 15
    (6.281, 1.526, None),
    (INF, 0.17, 1.525),
    (INF, 0.01971, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12174359B2/table-3")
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
