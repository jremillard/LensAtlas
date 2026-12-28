"""US7646542B2/table-2: microscope objective, 14 elements, 17.95 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 28.72

ROWS = [  # radius, thickness, index
    (29.6884, 5.4523, 1.673),  # 1
    (486.9661, 3.3962, 1.51633),
    (57.7601, 0.5248, None),
    (14.3451, 6.5584, 1.43875),
    (28.9605, 2.503, 1.788),  # 5
    (10.7118, 9.4155, None),
    (-15.1661, 2.1, 1.6134),
    (35.2899, 6.3026, 1.43875),
    (-16.67, 0.1279, None),
    (22.5419, 7.7124, 1.43875),  # 10
    (-15.83, 2.4, 1.7725),
    (154.047, 0.4724, None),
    (26.1937, 4.016, 1.497),
    (-177.3687, 1.2807, None),
    (-58.226, 2.5, 1.7725),  # 15
    (23.4122, 8.5103, 1.497),
    (-22.8619, 0.6147, None),
    (22.1261, 5.3088, 1.497),
    (-123.3491, 0.1634, None),
    (11.3001, 6.314, 1.603),  # 20
    (10.1532, 0.435, None),
    (8.4983, 7.435, 1.788),
    (6.2893, 1.48382, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7646542B2/table-2")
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
