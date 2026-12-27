"""US8953260B2/embodiment-2: camera lens, 7 elements, 44.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 44.9 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.51, 1.1, (1.8061, 33.3)),  # 1
    (15.296, 5.65, (1.6968, 55.5)),
    (62.949, 0.1, None),
    (28.553, 3.12, (1.713, 53.9)),
    (90.302, 2.89, None),  # 5
    (-198.933, 1.1, (1.618, 63.4)),
    (20.997, 7.41, None),
    (INF, 11.49, None),  # 8: stop
    (33.261, 4.31, (1.83481, 42.7)),
    (-40.992, 0.1, None),  # 10
    (32.698, 2.95, (1.7725, 49.6)),
    (721.47, 1.25, None),
    (-39.275, 1.1, (1.76182, 26.6)),
    (23.53, 20.7, None),
    (INF, 2.8, (1.5168, 64.2)),  # 15
    (INF, 0.69, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8953260B2/embodiment-2")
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
