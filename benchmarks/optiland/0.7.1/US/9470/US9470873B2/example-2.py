"""US9470873B2/example-2: camera lens, 15 elements, 1 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 1 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.37287, 0.1793, (1.83481, 42.73)),  # 1
    (-46.72174, 0.0069, None),
    (1.58542, 0.076, (1.497, 81.54)),
    (0.72283, 0.3232, None),
    (-2.5994, 0.0518, (1.84661, 23.78)),  # 5
    (1.13076, 0.321, None),
    (-2.75548, 0.2671, (1.90366, 31.32)),
    (-1.5287, 0.1449, None),
    (1.33416, 0.1899, (1.90366, 31.32)),
    (19.39212, 0.2145, None),  # 10
    (-4.61895, 0.0518, (1.54814, 45.79)),
    (1.84686, 0.1191, None),
    (-1.38631, 0.0518, (1.90366, 31.32)),
    (-4.19589, 0.104, (1.497, 81.54)),
    (-1.49515, 0.0069, None),  # 15
    (-24.7822, 0.0579, (1.71299, 53.87)),
    (-4.06038, 0.0967, (1.84661, 23.78)),
    (-1.78008, 0.0794, None),
    (INF, 0.2305, None),  # 19: stop
    (2.99508, 0.1082, (1.804, 46.57)),  # 20
    (-7.65353, 0.17, None),
    (5.54483, 0.0414, (1.62588, 35.7)),
    (1.07242, 0.067, None),
    (2.88794, 0.335, (1.497, 81.54)),
    (-0.63308, 0.0622, (1.84661, 23.78)),  # 25
    (-1.49754, 0.3705, None),
    (24.94631, 0.2107, (1.71299, 53.87)),
    (-1.462, 0.8781, None),
    (INF, 0.0794, (1.51633, 64.14)),
    (INF, 0.2622, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9470873B2/example-2")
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
