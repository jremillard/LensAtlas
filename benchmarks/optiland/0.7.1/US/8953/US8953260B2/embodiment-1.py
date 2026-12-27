"""US8953260B2/embodiment-1: camera lens, 7 elements, 46.33 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 46.33 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.807, 1.3, (1.87387, 28.7)),  # 1
    (16.174, 5.49, (1.7139, 53.2)),
    (60.506, 0.1, None),
    (33.39, 2.87, (1.79824, 45.1)),
    (94.571, 2.99, None),  # 5
    (-156.34, 1.2, (1.61799, 63.4)),
    (22.456, 6.81, None),
    (INF, 12.88, None),  # 8: stop
    (34.75, 4.41, (1.83481, 42.7)),
    (-44.687, 0.5, None),  # 10
    (33.66, 2.94, (1.83481, 42.7)),
    (287.183, 1.34, None),
    (-43.649, 1.2, (1.76495, 24.9)),
    (24.24, 21.48, None),
    (INF, 2.8, (1.51679, 64.2)),  # 15
    (INF, 0.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8953260B2/embodiment-1")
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
