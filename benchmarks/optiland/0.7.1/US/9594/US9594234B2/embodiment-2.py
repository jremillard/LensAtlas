"""US9594234B2/embodiment-2: telephoto lens, 27 elements, 151.912 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 151.912 / 4.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (507.2915, 3.0, (1.834, 37.34)),  # 1
    (170.5651, 0.02, (1.56732, 42.84)),
    (170.5651, 10.05, (1.497, 81.61)),
    (-546.9417, 0.3, None),
    (140.0409, 9.1, (1.497, 81.61)),  # 5
    (6747.4128, 64.0, None),
    (-462.7175, 4.4, (1.80518, 25.46)),
    (-59.7377, 0.01, (1.56732, 42.84)),
    (-59.7377, 1.6, (1.7554, 47.52)),
    (89.4635, 1.7, None),  # 10
    (84.1934, 4.0322, (1.80518, 25.46)),
    (-143.046, 0.01, (1.56732, 42.84)),
    (-143.046, 1.4, (1.83481, 42.72)),
    (103.1048, 4.3467, None),
    (-72.3495, 1.5, (1.90366, 31.31)),  # 15
    (-959.3316, 34.6165, None),
    (96.484, 4.8156, (1.497, 81.61)),
    (-93.3616, 0.2, None),
    (136.2135, 3.8473, (1.48749, 70.44)),
    (-135.3488, 0.2, None),  # 20
    (74.9337, 5.3536, (1.48749, 70.44)),
    (-69.9732, 0.01, (1.56732, 42.84)),
    (-69.9732, 1.5, (1.90366, 31.31)),
    (-1625.6271, 12.0, None),
    (-276.9348, 1.2, (1.80393, 37.39)),  # 25
    (24.9138, 0.01, (1.56732, 42.84)),
    (24.9138, 4.7931, (1.8395, 29.48)),
    (112.4209, 4.5, None),
    (INF, 28.9568, None),  # 29: stop
    (82.8644, 4.6, (1.50601, 60.25)),  # 30
    (-68.5146, 0.2, None),
    (38.3468, 5.4, (1.50163, 62.32)),
    (-58.6905, 0.01, (1.56732, 42.84)),
    (-58.6905, 3.3708, (1.90366, 31.31)),
    (1283.2003, 0.0, None),  # 35
    (INF, 9.6584, None),
    (101.8564, 1.3, (1.83481, 42.72)),
    (24.0855, 5.7488, None),
    (-73.4446, 1.3504, (1.48749, 70.44)),
    (24.7023, 0.01, (1.56732, 42.84)),  # 40
    (24.7023, 5.6, (1.66885, 31.91)),
    (-3665.3014, 51.0, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9594234B2/embodiment-2")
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
