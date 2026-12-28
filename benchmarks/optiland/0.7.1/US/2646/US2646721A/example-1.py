"""US2646721A/example-1: camera lens, 7 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.66609, 0.03364, (1.70315, 41.1)),  # 1
    (0.41154, 0.1327, (1.62095, 60.3)),
    (1.96575, 0.01028, None),
    (0.41154, 0.1327, (1.62095, 60.3)),
    (1.96575, 0.01495, None),  # 5
    (2.45896, 0.04859, (1.5325, 46.2)),
    (0.24988, 0.1293, None),
    (INF, 0.10432, None),  # 8: stop
    (-0.29417, 0.01962, (1.64783, 33.8)),
    (0.98213, 0.09812, (1.61948, 60.4)),  # 10
    (-0.41154, 0.00374, None),
    (2.45896, 0.06448, (1.70315, 41.1)),
    (-0.60869, 0.6002, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2646721A/example-1")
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
