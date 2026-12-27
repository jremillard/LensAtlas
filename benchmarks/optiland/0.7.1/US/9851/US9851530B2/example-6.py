"""US9851530B2/example-6: telephoto lens, 12 elements, 34.86 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 34.86 / 1.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.71086, 3.011, (1.72916, 54.68)),  # 1
    (-178.68742, 0.1, None),
    (20.36708, 1.299, (1.80518, 25.42)),
    (12.43284, 1.405, None),
    (12.75924, 4.746, (1.89286, 20.36)),  # 5
    (13.6299, 2.41, None),
    (-43.19334, 1.0, (1.84666, 23.78)),
    (34.42592, 4.812, None),
    (-11.47912, 2.218, (1.84666, 23.78)),
    (-34.33029, 5.664, (1.755, 52.32)),  # 10
    (-16.03634, 0.1, None),
    (341.10278, 2.22, (2.00272, 19.32)),
    (-63.8769, 4.349, None),
    (INF, 10.59, None),  # 14: stop
    (30.24931, 5.76, (1.497, 81.61)),  # 15
    (-38.2761, 1.32, (1.9165, 31.6)),
    (-76.84832, 16.21, None),
    (23.06722, 2.875, (1.9165, 31.6)),
    (13.26606, 4.977, (1.497, 81.54)),
    (40.41625, 2.0, None),  # 20
    (24.86707, 3.0, (1.51633, 64.14)),
    (123.95097, 2.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 7.518, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9851530B2/example-6")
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
