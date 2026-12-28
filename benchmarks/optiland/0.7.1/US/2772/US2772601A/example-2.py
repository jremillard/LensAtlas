"""US2772601A/example-2: camera lens, 6 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.79, 9.0, (1.717, 48)),  # 1
    (583.3, 2.5, (1.50137, 56.6)),
    (28.97, 18.36, None),
    (49.5, 10.0, (1.72019, 50.2)),
    (INF, 21.4, (1.5927, 35.4)),  # 5
    (41.2, 7.0, None),
    (INF, 1.0, None),  # 7: stop
    (-490, 2.5, (1.57501, 41.3)),
    (37, 12.1, (1.6425, 58.1)),
    (-45.55, 96.6645, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2772601A/example-2")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
