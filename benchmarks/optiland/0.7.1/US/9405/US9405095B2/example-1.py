"""US9405095B2/example-1: camera lens, 9 elements, 100 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.32644, 8.595, (1.744, 44.78)),  # 1
    (671.19394, 0.133, None),
    (56.55478, 11.199, (1.8061, 33.27)),
    (90.66373, 6.739, None),
    (144.99505, 6.342, (1.497, 81.54)),  # 5
    (655.54098, 1.843, (1.84661, 23.78)),
    (31.22907, 19.6, None),
    (INF, 10.32, None),  # 8: stop
    (-27.21338, 1.941, (1.51742, 52.43)),
    (319.36441, 12.741, (1.618, 63.33)),  # 10
    (-37.41115, 0.135, None),
    (235.29912, 5.172, (1.71299, 53.87)),
    (-94.97119, 5.942, None),
    (216.03099, 10.662, (1.497, 81.54)),
    (-86.45397, 3.989, (1.58144, 40.75)),  # 15
    (-411.54561, 4.937, None),
    (INF, 3.0, (1.58832, 41.28)),
    (INF, 41.066, None),
    (INF, 1.333, (1.5168, 64.2)),
    (INF, 0.267, None),  # 20
    (INF, 1.733, (1.5168, 64.2)),
    (INF, 7.736, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405095B2/example-1")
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
