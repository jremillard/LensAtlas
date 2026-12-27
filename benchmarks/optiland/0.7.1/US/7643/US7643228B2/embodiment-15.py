"""US7643228B2/embodiment-15: camera lens, 12 elements, 24.48 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 24.48 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (72.998, 3.78, (1.5959, 61.6)),  # 1
    (300.555, 0.15, None),
    (44.538, 1.0, (1.885, 41)),
    (16.752, 6.89, None),
    (18.821, 2.85, (1.85, 23)),  # 5
    (28.023, 4.09, None),
    (22.808, 0.9, (1.8628, 27.5)),
    (11.104, 2.76, None),
    (65.695, 1.98, (1.8551, 24.6)),
    (-74.883, 0.25, None),  # 10
    (-102.304, 7.35, (1.5283, 66.3)),
    (52.34, 3.42, None),
    (INF, 0.15, None),  # 13: stop
    (37.044, 4.55, (1.8313, 38.1)),
    (-20.625, 2.34, None),  # 15
    (-21.355, 5.02, (1.85, 23)),
    (30.815, 0.1, (1.5963, 13.9)),
    (27.846, 0.3, (1.7088, 21.6)),
    (39.99, 1.18, None),
    (-56.73, 2.18, (1.487, 70.4)),  # 20
    (-17.915, 0.15, None),
    (10923.846, 2.6, (1.7375, 52)),
    (-26.864, 38.000993, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-15")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
