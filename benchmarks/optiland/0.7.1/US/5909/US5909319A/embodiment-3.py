"""US5909319A/embodiment-3: telephoto lens, 14 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 200 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (238.742, 2.5, (1.80454, 39.6)),  # 1
    (85.61, 7.0, (1.49782, 82.6)),
    (-198, 0.3, None),
    (72.2, 6.0, (1.49782, 82.6)),
    (326.39, 6.5, None),  # 5
    (79, 3.1, (1.79631, 40.9)),
    (39.7, 8.8, (1.603, 65.5)),
    (5606.865, 6.7335, None),
    (252.272, 2.0, (1.62041, 60.3)),
    (31.635, 5.0, (1.80411, 46.4)),  # 10
    (65.971, 3.802, None),
    (-126, 1.5, (1.80411, 46.4)),
    (166, 4.4, (1.79504, 28.6)),
    (-66, 1.7, (1.64, 60)),
    (49.358, 2.0, None),  # 15
    (INF, 42.9932, None),  # 16: stop
    (1040.563, 2.0, (1.68893, 31.2)),
    (66.1, 6.0, (1.62041, 60.3)),
    (-60.023, 46.5, None),
    (-67.7, 2.5, (1.76684, 46.8)),  # 20
    (6038.104, 0.4, None),
    (114.6, 5.0, (1.54814, 45.9)),
    (-143.936, 57.3028, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5909319A/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
