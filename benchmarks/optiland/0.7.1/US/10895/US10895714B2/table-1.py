"""US10895714B2/table-1: telephoto lens, 16 elements, 392.543 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 392.543 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.203, 16.2, (1.5927, 35.31)),  # 1
    (720.83, 100.0, None),
    (102.935, 15.03, (1.43387, 95.1)),
    (-349.019, 0.25, None),
    (-340.206, 3.0, (1.85478, 24.8)),  # 5
    (82.422, 3.06, None),
    (83.827, 13.05, (1.43387, 95.1)),
    (-1054.911, 29.29, None),
    (69.179, 6.24, (1.89286, 20.36)),
    (130.865, 5.0, None),  # 10
    (64.898, 2.3, (1.673, 38.15)),
    (45.435, 2.03, None),
    (57.495, 6.55, (1.43387, 95.1)),
    (119.415, 7.99, None),
    (INF, 5.05, None),  # 15: stop
    (-5145.427, 1.87, (1.91082, 35.25)),
    (66.104, 33.29, None),
    (85.97, 2.5, (1.80809, 22.76)),
    (46.188, 10.04, (1.57501, 41.5)),
    (-112.535, 1.07, None),  # 20
    (179.837, 4.16, (1.8061, 33.27)),
    (-94.105, 1.44, (1.497, 81.54)),
    (38.338, 5.51, None),
    (-73.606, 1.47, (1.6968, 55.53)),
    (75.078, 4.05, None),  # 25
    (84.929, 7.29, (1.67542, 34.82)),
    (-188.548, 1.58, None),
    (89.906, 14.75, (1.67542, 34.82)),
    (-107.536, 2.0, (1.80518, 25.46)),
    (6528.688, 3.03, None),  # 30
    (INF, 2.2, (1.51633, 64.14)),
    (INF, 60.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10895714B2/table-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
