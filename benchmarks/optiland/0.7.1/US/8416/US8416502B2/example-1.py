"""US8416502B2/example-1: camera lens, 16 elements, 55.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 55.5 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (226.929, 1.7, (1.805, 25.4)),  # 1: stop
    (123.949, 12.04, (1.5957, 60.5)),
    (-353.548, 0.5, None),
    (59.378, 10.67, (1.497, 81.5)),
    (145.0, 0.5, None),  # 5
    (48.905, 8.27, (1.77354, 49.4)),
    (31.481, 13.03, None),
    (179.776, 1.7, (1.49814, 64.1)),
    (55.579, 6.5, None),
    (-135.0, 1.7, (1.49346, 66.3)),  # 10
    (41.531, 5.53, (1.82958, 34.8)),
    (978.174, 2.24, None),
    (-74.906, 1.7, (1.57171, 42.3)),
    (210.908, 60.72, None),
    (-41.246, 1.7, (1.72416, 37.1)),  # 15
    (86.206, 1.85, None),
    (-539.073, 3.65, (1.70795, 54.5)),
    (-67.957, 0.53, None),
    (98.301, 9.0, (1.805, 25.4)),
    (-88.981, 15.27, None),  # 20
    (69.107, 12.0, (1.497, 81.5)),
    (-65.744, 0.5, None),
    (150.798, 8.81, (1.497, 81.5)),
    (-43.038, 4.62, (1.72016, 32.3)),
    (48.078, 3.57, None),  # 25
    (246.574, 4.64, (1.487, 70.2)),
    (-136.913, 1.32, None),
    (63.234, 5.75, (1.70232, 55)),
    (903.292, 2.5, None),
    (INF, 43.0, (1.51633, 64.1)),  # 30
    (INF, 5.0, None),
    (INF, 23.0, (1.80518, 25.4)),
    (INF, 7.24, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8416502B2/example-1")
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
