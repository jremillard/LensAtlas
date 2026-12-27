"""US8248715B2/example-1: camera lens, 6 elements, 2.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.99, 1.0, (1.755, 52.3)),  # 1
    (4.22, 2.19, None),
    (INF, 0.8, (1.5831, 59.4)),
    (3.32, 1.13, None),
    (7.62, 2.4, (1.9229, 20.9)),  # 5
    (-55.34, 2.88, None),  # 6: stop
    (INF, 0.2, None),
    (9.56, 2.8, (1.755, 52.3)),
    (-3.58, 0.3, None),
    (-3.04, 0.8, (1.9229, 18.9)),  # 10
    (-6.78, 0.1, None),
    (7.58, 2.2, (1.713, 53.9)),
    (-21.97, 2.92, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-1")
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
