"""US7295381B2/example-1: camera lens, 7 elements, 5.66 mm, f/3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.66 / 3.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (-28.404, 0.7, (1.638539, 55.4)),  # 1
    (7.053, 0.65, None),
    (7.505, 1.8, (1.84666, 23.9)),
    (11.801, 20.87, None),
    (INF, 0.44, None),  # 5: stop
    (27.092, 1.4, (1.834, 37.2)),
    (-62.667, 0.1, None),
    (6.296, 2.15, (1.701536, 41.2)),
    (-13.179, 2.0, (1.805181, 25.4)),
    (4.967, 2.96, None),  # 10
    (12.8, 1.2, (1.834807, 42.7)),
    (-2062.312, 3.95, None),
    (16.42, 1.5, (1.51633, 64.1)),
    (-54.239, 3.96, None),
    (INF, 1.3, (1.51633, 64.1)),  # 15
    (INF, 0.503833, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7295381B2/example-1")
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
