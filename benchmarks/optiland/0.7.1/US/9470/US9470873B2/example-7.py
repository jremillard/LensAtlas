"""US9470873B2/example-7: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.35715, 0.1652, (1.83481, 42.73)),  # 1
    (-69.59278, 0.0069, None),
    (1.5669, 0.076, (1.497, 81.54)),
    (0.68277, 0.3392, None),
    (-2.12015, 0.0518, (1.80518, 25.42)),  # 5
    (1.21477, 0.3348, None),
    (-2.733, 0.2152, (1.83481, 42.73)),
    (-1.47603, 0.1337, None),
    (1.40467, 0.1657, (1.90366, 31.32)),
    (112.23599, 0.2036, None),  # 10
    (-10.80209, 0.0518, (1.57501, 41.5)),
    (1.82603, 0.1427, None),
    (-1.30234, 0.0518, (1.84661, 23.78)),
    (-3.59743, 0.1039, (1.497, 81.54)),
    (-1.71585, 0.0084, None),  # 15
    (-9.92938, 0.1225, (1.84661, 23.78)),
    (-1.66531, 0.0794, None),
    (INF, 0.2157, None),  # 18: stop
    (3.2289, 0.0833, (1.804, 46.57)),
    (-14.83331, 0.2418, None),  # 20
    (10.80062, 0.0414, (1.62588, 35.7)),
    (1.15746, 0.0513, None),
    (2.80595, 0.3177, (1.497, 81.54)),
    (-0.64819, 0.1015, (1.84661, 23.78)),
    (-1.39929, 0.0069, None),  # 25
    (-12.93548, 0.086, (1.57099, 50.8)),
    (-3.3102, 0.3824, None),
    (INF, 0.1674, (1.58913, 61.14)),
    (-1.46883, 0.8926, None),
    (INF, 0.0794, (1.51633, 64.14)),  # 30
    (INF, 0.2612, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9470873B2/example-7")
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
