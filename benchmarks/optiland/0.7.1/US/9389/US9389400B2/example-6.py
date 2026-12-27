"""US9389400B2/example-6: camera lens, 23 elements, 51.515 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 51.515 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (379.59503, 2.39, (1.801, 34.97)),  # 1
    (87.06343, 7.85, (1.497, 81.54)),
    (-423.40525, 0.2, None),
    (77.08956, 6.6, (1.43875, 94.94)),
    (505.15031, 0.2, None),  # 5
    (74.14509, 4.95, (1.497, 81.54)),
    (428.65265, 1.199, None),
    (95.00168, 5.71, (1.72047, 34.71)),
    (-42.18184, 1.55, (1.6223, 53.17)),
    (25.82252, 4.852, None),  # 10
    (-127.50772, 1.26, (1.497, 81.54)),
    (27.56506, 4.0, (1.84661, 23.88)),
    (102.1249, 3.395, None),
    (-31.04306, 1.25, (1.91082, 35.25)),
    (593.08219, 13.697, None),  # 15
    (-587.37289, 2.95, (1.801, 34.97)),
    (-43.88242, 0.1, None),
    (78.12881, 4.31, (1.618, 63.33)),
    (-42.34007, 1.15, (1.80518, 25.42)),
    (INF, 32.001, None),  # 20
    (INF, 1.3, None),  # 21: stop
    (27.72433, 6.373, (1.497, 81.54)),
    (-59.65321, 0.15, None),
    (34.01198, 2.55, (1.65412, 39.68)),
    (93.88248, 1.61, None),  # 25
    (-54.4121, 1.21, (1.90366, 31.31)),
    (23.35543, 5.569, (1.497, 81.54)),
    (-77.98799, 2.5, None),
    (394.61491, 3.771, (1.80518, 25.42)),
    (-24.49939, 0.95, (1.58913, 61.13)),  # 30
    (37.65964, 2.511, None),
    (-48.39346, 1.05, (1.801, 34.97)),
    (60.29812, 4.948, None),
    (52.39389, 5.299, (1.8, 29.84)),
    (-39.28541, 3.134, None),  # 35
    (53.7555, 7.501, (1.48749, 70.24)),
    (-26.62926, 1.31, (1.80518, 25.42)),
    (-98.73317, 6.921, None),
    (-26.89205, 1.31, (1.91082, 35.25)),
    (-46.99846, 18.856, None),  # 40
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.001353, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389400B2/example-6")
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
