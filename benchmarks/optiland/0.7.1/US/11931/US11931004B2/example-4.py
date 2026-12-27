"""US11931004B2/example-4: camera lens, 4 elements, 0.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.43 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.561, 35.4683)),  # 1: stop
    (0.5, 1.0, (1.58913, 61.13)),
    (-0.5, 0.0, None),
    (INF, 0.0, None),
    (0.5, 1.0, (1.58913, 61.13)),  # 5
    (-0.5, 0.1, (1.561, 35.4683)),
    (INF, 1000.0, None),
    (INF, -1000.0, None),
    (INF, -0.2635, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11931004B2/example-4")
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
