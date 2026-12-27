"""US10061102B2/example-4: camera lens, 11 elements, 34.955 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 34.955 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-395.61328, 3.5, (1.757, 47.82)),  # 1
    (-74.63568, 0.1, None),
    (-182.39581, 1.0, (1.59551, 39.24)),
    (23.10826, 4.118, None),
    (26.8084, 4.116, (1.8061, 33.27)),  # 5
    (-322.0427, 9.028, None),
    (INF, 2.433, None),  # 7: stop
    (-28.41721, 0.75, (1.7552, 27.51)),
    (59.99152, 3.556, None),
    (-15.4263, 1.0, (2.00069, 25.46)),  # 10
    (2103.93336, 5.996, (1.64, 60.08)),
    (-18.95009, 0.1, None),
    (-260.03809, 5.069, (2.00069, 25.46)),
    (-27.80909, 6.543, None),
    (30.64804, 7.035, (1.497, 81.61)),  # 15
    (-41.18787, 0.75, (1.79952, 42.22)),
    (-336.53718, 17.934, None),
    (41.63566, 2.242, (1.8061, 33.27)),
    (17.98896, 6.005, (1.497, 81.54)),
    (-136.2433, 7.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 15.313, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10061102B2/example-4")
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
