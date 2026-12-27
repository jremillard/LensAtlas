"""US12591124B2/example-3: camera lens, 6 elements, 200 mm. Optiland 0.7.1.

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
    (INF, 160.0, None),  # 1: stop
    (119.6, 14.0, (1.4978, 82.57)),
    (-87.8, 7.0, (1.6074, 56.74)),
    (83.68, 9.5, None),
    (92.19, 14.0, (1.4978, 82.57)),  # 5
    (-665.19, 44.0, None),
    (227.2, 12.0, (1.6477, 33.73)),
    (-235.4, 0.5, None),
    (57.79, 19.0, (1.4978, 82.57)),
    (1369.4, 18.0, (1.673, 38.15)),  # 10
    (36.76, 101.44, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-3")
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
