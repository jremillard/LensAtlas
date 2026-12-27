"""US9541743B2/example-16: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.549, 0.874, (1.80518, 25.42)),  # 1
    (13.3935, 3.988, (1.72047, 34.71)),
    (-34212.0665, 0.062, None),
    (21.1772, 2.08, (1.7725, 49.6)),
    (2815.0492, 1.245, None),  # 5
    (75.0061, 0.622, (1.618, 63.33)),
    (9.5305, 2.429, None),
    (-24.4663, 0.625, (1.618, 63.33)),
    (9.2585, 2.237, (1.738, 32.26)),
    (36.2329, 9.186, None),  # 10
    (INF, 1.867, None),  # 11: stop
    (-9.5751, 0.626, (1.8061, 40.92)),
    (18.5396, 2.597, (1.51742, 52.43)),
    (-17.727, 3.486, None),
    (58.5114, 2.611, (1.80518, 25.42)),  # 15
    (-33.7601, 5.936, None),
    (15.5439, 3.543, (1.497, 81.54)),
    (-90.1437, 4.275, None),
    (-59.6413, 0.626, (1.8061, 40.92)),
    (11.6284, 3.762, (1.497, 81.54)),  # 20
    (-19.9931, 0.062, None),
    (45.3783, 1.745, (1.58913, 61.14)),
    (-32.7877, 0.547, None),
    (-18.2012, 0.529, (1.80518, 25.42)),
    (-39.9972, 0.463, None),  # 25
    (22.1653, 1.763, (1.62299, 58.16)),
    (-214748.3648, 5.616, None),
    (INF, 21.781, (1.51633, 64.14)),
    (INF, 0.933, (1.50847, 61.19)),
    (INF, 0.002285, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-16")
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
