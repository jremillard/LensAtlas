"""US7869132B2/embodiment-4: microscope objective, 12 elements, 7.134 mm, NA 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.9815

ROWS = [  # radius, thickness, index
    (9.7731, 3.0, 1.673),  # 1
    (10.7329, 14.8078, None),
    (-5.9115, 2.2, 1.741),
    (-160.6704, 10.2209, 1.497),
    (-10.6159, 0.2701, None),  # 5
    (24.7961, 1.9, 1.673),
    (13.1562, 9.5309, 1.43875),
    (-14.9377, 1.9, 1.741),
    (-42.8888, 0.5098, None),
    (18.7485, 9.7803, 1.43875),  # 10
    (-13.2047, 1.9, 1.673),
    (-66.3182, 5.2839, 1.43875),
    (-19.6651, 0.8915, None),
    (11.5946, 3.2799, 1.56907),
    (28.0186, 0.3535, None),  # 15
    (6.3534, 4.4108, 1.7725),
    (6.0537, 1.5, 1.45847),
    (INF, 1.8048, 1.33422),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7869132B2/embodiment-4")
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
