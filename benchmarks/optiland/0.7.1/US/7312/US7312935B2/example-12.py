"""US7312935B2/example-12: camera lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.563, 4.18, (1.885, 41)),  # 1
    (67.516, 0.15, None),
    (30.259, 3.28, (1.885, 41)),
    (33.221, 1.5, None),
    (61.286, 1.8, (1.85, 23)),  # 5
    (20.538, 0.8, (1.6959, 17.7)),
    (25.113, 3.76, None),
    (59.621, 1.95, (1.8745, 33.4)),
    (114.083, 6.43, None),
    (INF, 4.3, None),  # 10: stop
    (-91.143, 3.0, (1.885, 41)),
    (-55.759, 1.38, None),
    (-32.366, 6.21, (1.7578, 28.9)),
    (-137.166, 4.79, (1.885, 41)),
    (-39.141, 76.572902, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-12")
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
