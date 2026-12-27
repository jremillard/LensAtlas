"""US11009676B2/example-4: telephoto lens, 9 elements, 48.512 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 48.512 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.58357, 4.283, (1.7725, 49.6)),  # 1
    (177.00608, 0.2, None),
    (17.68049, 4.135, (1.618, 63.33)),
    (139.41731, 0.81, (1.58144, 40.75)),
    (12.64057, 3.96, None),  # 5
    (INF, 6.622, None),  # 6: stop
    (-18.91744, 0.81, (1.60342, 38.03)),
    (21.15389, 5.846, (1.618, 63.33)),
    (-26.7295, 0.2, None),
    (364.10127, 2.871, (1.85026, 32.27)),  # 10
    (-57.09427, 0.1, None),
    (-96.19095, 1.0, (1.51742, 52.43)),
    (24.56826, 8.855, None),
    (25.90085, 6.874, (1.618, 63.33)),
    (-34.66855, 5.437, None),  # 15
    (-22.50359, 1.0, (1.51742, 52.43)),
    (-3450517.22686, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.356, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-4")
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
