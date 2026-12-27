"""US8040618B2/example-4: camera lens, 6 elements, 4.54 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.54 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.661, 2.2, (1.883, 40.8)),  # 1
    (2.841, 1.78, None),
    (34.09, 1.6, (1.92286, 18.9)),
    (-6.352, 0.1, None),
    (INF, 0.98, None),  # 5: stop
    (-6.298, 0.7, (1.92286, 18.9)),
    (12.83, 0.75, None),
    (-59.8, 2.59, (1.713, 53.9)),
    (-4.704, 1.19, None),
    (8.701, 2.42, (1.755, 52.3)),  # 10
    (-7.66, 1.1, None),
    (-4.999, 0.65, (1.92286, 18.9)),
    (-10.0, 4.59, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-4")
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
