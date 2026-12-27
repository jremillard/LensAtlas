"""US10401593B2/example-7: camera lens, 9 elements, 16.027 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.027 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.17511, 3.2, (1.51823, 58.9)),  # 1
    (11.693, 2.5, None),
    (INF, 1.4, (1.51742, 52.43)),
    (13.52572, 5.88, None),
    (28.52199, 4.5, (1.8515, 40.78)),  # 5
    (-12.742, 2.26, (1.6727, 32.1)),
    (-68.26887, 8.5, None),
    (INF, 0.92, None),  # 8: stop
    (12.15069, 4.3, (1.8515, 40.78)),
    (86.04219, 0.3, None),  # 10
    (INF, 1.5, (1.76182, 26.52)),
    (9.24776, 1.78, None),
    (481.54314, 5.29, (1.618, 63.33)),
    (-8.196, 1.41, (2.00069, 25.46)),
    (-16.34972, 1.7, None),  # 15
    (50.36544, 2.8, (1.95375, 32.32)),
    (-50.36544, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 6.861, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-7")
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
