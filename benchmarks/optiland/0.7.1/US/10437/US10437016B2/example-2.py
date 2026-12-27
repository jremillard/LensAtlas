"""US10437016B2/example-2: camera lens, 9 elements, 16.46 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.46 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.53196, 3.0, (1.85896, 22.73)),  # 1
    (12.76478, 3.017, None),
    (INF, 2.2, (1.5168, 64.2)),
    (12.59175, 4.938, None),
    (24.28282, 4.5, (1.804, 46.58)),  # 5
    (-14.12611, 1.731, (1.51742, 52.43)),
    (-190.31176, 8.5, None),
    (INF, 1.407, None),  # 8: stop
    (10.71771, 3.7, (1.8042, 46.5)),
    (27.18793, 0.9, None),  # 10
    (INF, 1.0, (1.72825, 28.32)),
    (9.41592, 1.8, None),
    (62.9512, 5.21, (1.59522, 67.73)),
    (-8.1, 1.9, (2.00069, 25.46)),
    (-13.8628, 0.1, None),  # 15
    (26.24165, 2.8, (1.8515, 40.78)),
    (171.47944, 13.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.05, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10437016B2/example-2")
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
