"""US8305687B2/embodiment-3: camera lens, 18 elements, 72.1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 72.1 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (153.952, 2.2, (1.83481, 42.7)),  # 1
    (73.549, 10.0, (1.48749, 70.4)),
    (546.771, 0.1, None),
    (74.057, 7.5, (1.497, 81.6)),
    (161.838, 14.16, None),  # 5
    (74.341, 2.5, (1.84666, 23.8)),
    (62.372, 2.625, None),
    (85.461, 8.23, (1.62041, 60.3)),
    (INF, 2.52, None),
    (INF, 1.9, (1.7552, 27.5)),  # 10
    (34.274, 5.695, None),
    (-117.046, 1.8, (1.48749, 70.4)),
    (37.574, 7.0, (1.92286, 20.9)),
    (INF, 2.417, None),
    (-66.646, 1.9, (1.8061, 40.7)),  # 15
    (INF, 40.354, None),
    (-743.039, 5.0, (1.497, 81.6)),
    (-101.925, 0.2, None),
    (120.554, 8.0, (1.48749, 70.4)),
    (-50.222, 2.0, (1.7495, 35)),  # 20
    (-108.301, 11.683, None),
    (INF, 1.0, None),  # 22: stop
    (43.248, 2.0, (1.80518, 25.5)),
    (25.085, 9.5, (1.6968, 55.5)),
    (63.37, 14.035, None),  # 25
    (60.234, 13.95, (1.84666, 23.8)),
    (-34.954, 3.0, (1.72342, 38)),
    (35.829, 6.484, None),
    (53.989, 9.0, (1.48749, 70.4)),
    (-25.86, 2.2, (1.84666, 23.8)),  # 30
    (-93.097, 56.27, None),
    (INF, 3.0, (1.51872, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8305687B2/embodiment-3")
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
