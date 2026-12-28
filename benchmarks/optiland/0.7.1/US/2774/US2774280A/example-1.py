"""US2774280A/example-1: camera lens, 8 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6253, 0.035, (1.651, 55.8)),  # 1
    (-3.2258, 0.0002, None),
    (0.5102, 0.047, (1.651, 55.8)),
    (-3.3333, 0.03, (1.5263, 51)),
    (0.6452, 0.024, None),  # 5
    (-1.0309, 0.027, (1.6727, 32.2)),
    (0.831, 0.027, None),
    (INF, 0.02, None),  # 8: stop
    (-1.0309, 0.027, (1.6727, 32.2)),
    (0.831, 0.024, None),  # 10
    (-0.6452, 0.03, (1.5263, 51)),
    (3.3333, 0.047, (1.651, 55.8)),
    (-0.5102, 0.0002, None),
    (2.7027, 0.035, (1.651, 55.8)),
    (-0.6363, 0.8015, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2774280A/example-1")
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
