"""US11079569B2/embodiment-2: camera lens, 5 elements, 2.872 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.872 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.363, 0.641, (1.74, 55)),  # 1
    (2.419, 4.315, None),
    (INF, -0.019, None),  # 3: stop
    (26.779, 2.423, (1.77, 49.6)),
    (-12.178, 1.452, None),  # 5
    (-15.199, 0.83, (1.95, 30.9)),
    (-6.411, 0.099, None),
    (6.984, 2.504, (1.62, 63.4)),
    (-4.431, 0.4, (2.1, 17)),
    (-11.72, 4.53, None),  # 10
    (INF, 0.4, (1.52, 54.5)),
    (INF, 0.125, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11079569B2/embodiment-2")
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
