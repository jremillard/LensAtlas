"""US8351135B2/example-2: camera lens, 4 elements, 2.553 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.553 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.116, 2.497, (1.5362, 56)),  # 1
    (-3.276, 1.476, None),
    (INF, 0.149, None),  # 3: stop
    (5.549, 2.3, (1.5362, 56)),
    (-0.705, 0.089, None),  # 5
    (-0.467, 0.351, (1.6381, 23.2)),
    (-0.748, 0.094, None),
    (2.944, 0.7, (1.5362, 56)),
    (1.198, 1.027, None),
    (INF, 0.3, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

CONICS = {
    1: -0.6081996,
    2: -1.2289463,
    4: 32.64977,
    5: -4.382133,
    6: -3.138252,
    7: -4.230202,
    8: -11.00011,
    9: -1.07256099,
}  # by surface


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8351135B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in CONICS:
        extra = {"conic": CONICS[i]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
