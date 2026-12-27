"""US7158320B2/table-11: telephoto lens, 7 elements, 294.98 mm, f/4.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 294.98 / 4.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (216.85, 11.0, (1.48749, 70.2)),  # 1
    (-158.341, 4.0, (1.721507, 29.2)),
    (-1489.317, 0.15, None),
    (65.26, 9.1, (1.48749, 70.2)),
    (164.434, 59.51, None),  # 5
    (32.371, 4.43, (1.58913, 61.2)),
    (29.906, 14.82, None),
    (INF, 2.18, None),  # 8: stop
    (69.758, 3.6, (1.592701, 35.3)),
    (-251.155, 2.0, None),  # 10
    (-73.122, 1.7, (1.772499, 49.6)),
    (91.481, 30.5, None),
    (INF, 2.5, None),
    (592.425, 2.0, (1.51633, 64.2)),
    (INF, 82.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7158320B2/table-11")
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
