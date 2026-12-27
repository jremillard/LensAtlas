"""US9405095B2/example-2: camera lens, 9 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.14408, 10.9, (1.7725, 49.6)),  # 1
    (1296.19109, 8.489, None),
    (48.35243, 9.998, (1.80518, 25.42)),
    (56.9554, 0.267, None),
    (56.77243, 7.04, (1.618, 63.33)),  # 5
    (93.37192, 3.349, None),
    (163.36512, 2.526, (1.84666, 23.78)),
    (30.94222, 20.581, None),
    (INF, 13.67, None),  # 9: stop
    (-26.13455, 2.098, (1.62004, 36.26)),  # 10
    (-231.89447, 9.656, (1.618, 63.33)),
    (-32.00752, 0.267, None),
    (230.31263, 5.674, (1.834, 37.16)),
    (-97.65407, 1.98, None),
    (196.10293, 9.977, (1.497, 81.54)),  # 15
    (-120.41841, 2.234, (1.8061, 33.27)),
    (-318.64193, 2.009, None),
    (INF, 2.009, (1.90682, 21.2)),
    (INF, 4.017, None),
    (INF, 3.08, (1.5168, 64.2)),  # 20
    (INF, 48.916, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405095B2/example-2")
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
