"""US8040618B2/example-3: camera lens, 6 elements, 4.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.75 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.24, 2.1, (1.90366, 31.3)),  # 1
    (2.841, 1.95, None),
    (18.38, 2.15, (1.84666, 23.8)),
    (-6.547, 0.78, None),
    (INF, 1.02, None),  # 5: stop
    (-9.186, 0.7, (1.92286, 18.9)),
    (15.73, 0.75, None),
    (INF, 2.2, (1.713, 53.9)),
    (-5.53, 0.2, None),
    (9.193, 2.52, (1.788, 47.4)),  # 10
    (-9.193, 1.09, None),
    (-5.876, 0.65, (1.92286, 18.9)),
    (-17.48, 4.93, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-3")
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
