"""US10914963B2/example-1: telephoto lens, 20 elements, 88.2 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 88.2 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.525, 5.42, (1.7859, 44.2)),  # 1
    (-147.78, 1.66, None),
    (72.356, 6.0, (1.497, 81.54)),
    (-74.014, 0.26, None),
    (-70.34, 1.8, (1.8, 29.84)),  # 5
    (311.675, 0.15, None),
    (46.351, 4.03, (1.497, 81.54)),
    (179.178, 2.51, None),
    (-293.699, 1.5, (1.618, 63.4)),
    (32.214, 2.58, None),  # 10
    (-208.575, 1.3, (1.72047, 34.71)),
    (20.687, 0.01, (1.56384, 60.67)),
    (20.687, 4.14, (1.8081, 22.76)),
    (66.434, 21.67, None),
    (INF, 0.63, None),  # 15: stop
    (-998.602, 2.83, (1.48749, 70.23)),
    (-82.031, 19.17, None),
    (62.385, 3.79, (1.6968, 55.53)),
    (-70.642, 0.15, None),
    (72.07, 4.63, (1.618, 63.4)),  # 20
    (-34.539, 0.01, (1.56384, 60.67)),
    (-34.539, 1.3, (1.85478, 24.8)),
    (-170.763, 5.0, None),
    (-129.298, 1.2, (1.68893, 31.07)),
    (51.629, 9.3, None),  # 25
    (-60.327, 3.83, (1.8081, 22.76)),
    (-19.921, 0.01, (1.56384, 60.67)),
    (-19.921, 1.2, (1.6223, 53.17)),
    (30.728, 2.54, None),
    (-185.329, 1.2, (1.85478, 24.8)),  # 30
    (94.973, 2.5, None),
    (74.693, 5.37, (1.7859, 44.2)),
    (-84.211, 0.15, None),
    (55.425, 4.38, (1.788, 47.37)),
    (-204.302, 28.22, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10914963B2/example-1")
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
