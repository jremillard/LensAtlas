"""US12591124B2/example-4: camera lens, 6 elements, 200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 170.0, None),  # 1: stop
    (132.33, 10.0, (1.4978, 82.57)),
    (-85.6, 8.0, (1.6127, 58.54)),
    (92.39, 10.74, None),
    (101.48, 10.0, (1.4978, 82.57)),  # 5
    (-402.8, 52.2, None),
    (237.21, 7.0, (1.6259, 35.72)),
    (-242.47, 0.5, None),
    (57.06, 19.5, (1.4978, 82.57)),
    (554.55, 18.0, (1.673, 38.15)),  # 10
    (36.66, 103.44, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-4")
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
