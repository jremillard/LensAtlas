"""US10274698B2/example-2: camera lens, 21 elements, 46.018 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 46.018 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (444.09255, 2.0, (1.48749, 70.24)),  # 1
    (52.74249, 1.277, None),
    (51.60553, 4.074, (1.84667, 23.79)),
    (82.16037, 6.492, None),
    (-192.52874, 2.0, (1.83481, 42.72)),  # 5
    (164.76639, 2.437, None),
    (213.97971, 6.245, (1.497, 81.54)),
    (-91.3481, 8.821, None),
    (79.05562, 2.2, (1.84667, 23.79)),
    (45.42169, 8.968, (1.43875, 94.66)),  # 10
    (3885.55273, 0.121, None),
    (56.53743, 6.889, (1.72916, 54.68)),
    (623.26062, 11.064, None),
    (-236.74725, 1.201, (1.91082, 35.25)),
    (33.97322, 4.547, None),  # 15
    (-32.31626, 1.259, (1.497, 81.54)),
    (49.03995, 0.537, None),
    (53.1699, 3.803, (1.89286, 20.36)),
    (-223.44243, 1.21, (1.85478, 24.8)),
    (-545.46043, 24.681, None),  # 20
    (188.34121, 3.368, (1.95375, 32.32)),
    (-87.65364, 0.2, None),
    (124.41235, 5.152, (1.59282, 68.62)),
    (-40.49428, 1.2, (1.78472, 25.68)),
    (2078.18432, 13.393, None),  # 25
    (INF, 3.704, None),  # 26: stop
    (32.47074, 10.709, (1.43875, 94.66)),
    (-31.91695, 1.201, (1.734, 51.47)),
    (152.33524, 3.659, None),
    (229.76082, 4.671, (1.6668, 33.05)),  # 30
    (-42.20381, 1.625, None),
    (31.9431, 5.743, (1.603, 65.44)),
    (-109.17735, 1.2, (1.91082, 35.25)),
    (26.09253, 7.246, None),
    (45.09147, 2.586, (1.90366, 31.31)),  # 35
    (111.38681, 4.689, None),
    (-22.26014, 1.201, (1.48749, 70.24)),
    (-30.51955, 5.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 28.387, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-2")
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
