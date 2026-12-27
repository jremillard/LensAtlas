"""US8953260B2/embodiment-3: camera lens, 7 elements, 50.02 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 50.02 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.922, 1.0, (1.83208, 22.9)),  # 1
    (22.33, 0.48, None),
    (23.306, 5.89, (1.763917, 47.9)),
    (-368.292, 0.1, None),
    (20.718, 3.94, (1.487, 70.5)),  # 5
    (29.56, 4.15, None),
    (-137.854, 1.0, (1.617998, 63.4)),
    (18.699, 6.32, None),
    (INF, 11.2, None),  # 9: stop
    (56.437, 3.47, (1.774319, 70)),  # 10
    (-44.083, 0.1, None),
    (98.217, 2.92, (1.812801, 44.1)),
    (-52.506, 3.03, None),
    (-33.398, 1.0, (1.786907, 24.2)),
    (69.168, 21.21, None),  # 15
    (INF, 2.8, (1.516798, 64.2)),
    (INF, 0.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8953260B2/embodiment-3")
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
