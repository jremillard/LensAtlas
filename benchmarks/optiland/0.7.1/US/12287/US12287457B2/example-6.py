"""US12287457B2/example-6: camera lens, 19 elements, 32.018 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 32.018 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.18024, 2.0, (1.49479, 65.2)),  # 1
    (29.47046, 18.106, None),
    (-36.84151, 1.86, (1.67719, 31.63)),
    (-1489.58852, 5.376, (1.94487, 17.76)),
    (-112.5959, 0.543, None),  # 5
    (14168.97705, 3.976, (1.92303, 18.85)),
    (-143.82995, 1.61, (1.62034, 35.97)),
    (119.16826, 0.334, None),
    (90.16679, 17.02, (1.59334, 61.41)),
    (-35.19591, 2.0, (1.95777, 19.6)),  # 10
    (-55.64928, 0.1, None),
    (442.67467, 4.0, (2, 15)),
    (-281.775, 2.067, None),
    (107.5344, 9.938, (1.58991, 61.54)),
    (-130.88888, 0.1, None),  # 15
    (54.47414, 3.454, (1.61128, 60.72)),
    (84.19147, 1.14, None),
    (32.10976, 9.257, (1.92245, 35.76)),
    (117.96927, 1.0, (1.99193, 22.8)),
    (30.99102, 3.205, None),  # 20
    (70.43978, 1.3, (1.80198, 24.9)),
    (23.0145, 7.0, None),
    (INF, 7.0, None),  # 23: stop
    (81.6695, 2.5, (1.95028, 32.97)),
    (-319.96827, 2.713, None),  # 25
    (-25.82889, 1.2, (1.97068, 16.51)),
    (-90.31078, 5.672, (1.618, 63.33)),
    (-28.34558, 0.1, None),
    (48.38611, 5.0, (1.9611, 31.89)),
    (-74.68695, 1.21, (1.52755, 49.83)),  # 30
    (25.37518, 3.0, None),
    (59.81778, 4.066, (1.93892, 29.21)),
    (-169.40853, 11.01, None),
    (INF, 2.15, (1.54763, 54.98)),
    (INF, 1.31, None),  # 35
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 1.125, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12287457B2/example-6")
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
