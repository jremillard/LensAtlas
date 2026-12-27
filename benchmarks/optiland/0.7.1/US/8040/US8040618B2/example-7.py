"""US8040618B2/example-7: camera lens, 6 elements, 4.74 mm, f/4.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 4.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.473, 2.1, (1.90366, 31.3)),  # 1
    (2.859, 2.4, None),
    (23.61, 2.39, (1.84666, 23.8)),
    (-6.424, 0.25, None),
    (INF, 0.94, None),  # 5: stop
    (-5.257, 0.7, (1.92286, 18.9)),
    (30.52, 0.75, None),
    (INF, 2.22, (1.713, 53.9)),
    (-5.106, 0.2, None),
    (8.422, 2.4, (1.788, 47.4)),  # 10
    (-8.422, 1.12, None),
    (-4.998, 0.65, (1.92286, 18.9)),
    (-15.48, 4.79, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-7")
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
