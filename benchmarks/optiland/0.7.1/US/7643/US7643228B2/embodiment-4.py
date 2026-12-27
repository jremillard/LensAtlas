"""US7643228B2/embodiment-4: telephoto lens, 16 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 294 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 3.3, (1.586, 58.6)),  # 1
    (INF, 0.15, None),
    (155.141, 8.31, (1.5797, 62.6)),
    (-266.2, 1.5, (1.6959, 17.7)),
    (-167.163, 0.05, (1.5425, 29)),  # 5
    (-220.744, 0.15, None),
    (92.229, 7.11, (1.5387, 65.5)),
    (532.897, 3.14, None),
    (-269.965, 3.4, (1.8654, 28.7)),
    (130.581, 0.15, None),  # 10
    (84.739, 8.54, (1.4873, 70.4)),
    (-562.348, 19.08, None),
    (41.082, 3.0, (1.487, 70.4)),
    (36.019, 10.63, None),
    (INF, 0.0, None),  # 15: stop
    (INF, 4.0, None),
    (169.956, 3.76, (1.7498, 26.2)),
    (-111.526, 2.0, (1.8819, 38.5)),
    (81.708, 31.37, None),
    (93.664, 1.6, (1.85, 23)),  # 20
    (28.356, 6.58, (1.6279, 42)),
    (-61.505, 0.15, None),
    (INF, 0.0, None),
    (78.718, 6.43, (1.861, 26.8)),
    (-42.7, 1.5, (1.7568, 51)),  # 25
    (24.842, 5.87, None),
    (-27.135, 1.5, (1.5906, 61.9)),
    (-86.343, 3.52, None),
    (45.811, 9.72, (1.5202, 53.8)),
    (-29.816, 3.0, (1.885, 41)),  # 30
    (-67.113, 65.445224, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-4")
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
