"""US9257470B2/example-3: camera lens, 3 elements, 4.565 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is 0 in front of it, no result depends on that
EPD = 4.565 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5502, 1.04433, (1.52528, 55.98)),  # 1: stop
    (7.2278, 0.53487, None),
    (-1.77007, 0.39136, (1.61422, 25.58)),
    (-3.83009, 0.37033, None),
    (2.89854, 1.30455, (1.52528, 65.95)),  # 5
    (3.70629, 0.5254, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.3, None),
    (INF, 0.15, (1.45844, 67.83)),
    (INF, 0.31088, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9257470B2/example-3")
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
