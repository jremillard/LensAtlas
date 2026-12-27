"""US9405106B2/example-1: camera lens, 14 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.78494, 0.21135, (1.72916, 54.68)),  # 1
    (9.115908, 0.00238, None),
    (1.13297, 0.23805, (1.8061, 33.27)),
    (0.604269, 0.15954, None),
    (1.681453, 0.0476, (1.48749, 70.23)),  # 5
    (0.496523, 0.11903, None),
    (0.647244, 0.21424, (1.76182, 26.52)),
    (1.004037, 0.04835, None),
    (5.365038, 0.0476, (1.48749, 70.23)),
    (0.581188, 0.13951, None),  # 10
    (-0.552693, 0.14307, (1.497, 81.54)),
    (-0.371302, 0.14283, (1.834, 37.16)),
    (-0.595704, 0.00238, None),
    (1.118642, 0.33351, (1.497, 81.54)),
    (-0.532675, 0.08451, (1.51823, 58.9)),  # 15
    (-1.046698, 0.13657, None),
    (INF, 0.41156, None),  # 17: stop
    (-12.37235, 0.15933, (1.497, 81.54)),
    (-0.560183, 0.0357, (1.79952, 42.22)),
    (-1.118128, 0.32351, None),  # 20
    (1.388605, 0.10107, (1.497, 81.54)),
    (11.860127, 0.06097, None),
    (2.218952, 0.04761, (1.804, 46.58)),
    (0.898894, 0.26511, None),
    (1.058433, 0.194, (1.72916, 54.68)),  # 25
    (-12.91019, 0.23805, None),
    (INF, 0.05475, (1.51633, 64.14)),
    (INF, 0.40157, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405106B2/example-1")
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
