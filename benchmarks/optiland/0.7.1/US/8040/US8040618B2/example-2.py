"""US8040618B2/example-2: camera lens, 6 elements, 4.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.56, 2.1, (1.72916, 54.7)),  # 1
    (2.962, 1.6, None),
    (24.33, 2.13, (2.00069, 25.5)),
    (-7.467, 0.1, None),
    (INF, 1.68, None),  # 5: stop
    (-10.74, 0.99, (2.14352, 17.8)),
    (13.54, 0.75, None),
    (97.3, 2.5, (1.755, 52.3)),
    (-5.444, 0.2, None),
    (11.13, 3.0, (1.755, 52.3)),  # 10
    (-9.256, 1.09, None),
    (-6.265, 0.65, (1.84666, 23.8)),
    (-11.89, 4.85, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-2")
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
