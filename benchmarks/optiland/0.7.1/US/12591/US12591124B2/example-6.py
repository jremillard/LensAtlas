"""US12591124B2/example-6: camera lens, 8 elements, 200 mm. Optiland 0.7.1.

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
    (408.401, 7.0, (1.456, 91.36)),
    (-84.103, 2.0, (1.6134, 44.27)),
    (68.057, 9.0, (1.575, 41.51)),
    (-181.483, 100.0, None),  # 5
    (98.58, 6.0, (1.456, 91.36)),
    (166.731, 5.0, (1.6134, 44.27)),
    (113.691, 9.0, (1.456, 91.36)),
    (-256.75, 11.72, None),
    (64.312, 15.0, (1.4978, 82.57)),  # 10
    (52.888, 15.2, (1.738, 32.33)),
    (33.548, 83.96, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-6")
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
