"""US2771817A/example-1: camera lens, 7 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.3, 4.57, (1.7551, 47.2)),  # 1
    (85.63, 0.87, None),
    (38.47, 6.36, (1.734, 51)),
    (289.2, 3.48, (1.617, 36.6)),
    (26.79, 8.3, None),  # 5
    (INF, 8.0, None),  # 6: stop
    (-28.8, 1.98, (1.689, 30.9)),
    (365.9, 6.01, (1.7767, 44.7)),
    (-36, 4.11, None),
    (-282.9, 3.5, (1.8804, 41.1)),  # 10
    (-68.09, 1.1, None),
    (-47.89, 2.33, (1.8037, 41.8)),
    (-60.87, 73.0026, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2771817A/example-1")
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
