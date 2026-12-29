"""US2601592A/example-1: camera lens, 6 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.2421, 0.06, (1.657, 50.8)),  # 1
    (0.5507, 0.035, None),
    (0.5, 0.03, (1.6258, 35.7)),
    (0.1702, 0.024, None),
    (0.2967, 0.03, (1.6134, 59.3)),  # 5
    (0.5025, 0.0365, None),
    (INF, 0.0365, None),  # 7: stop
    (-0.9009, 0.023, (1.6098, 58.3)),
    (-0.4, 0.026, None),
    (-0.197, 0.03, (1.6132, 36.9)),  # 10
    (-0.8547, 0.03, None),
    (-0.9091, 0.05, (1.657, 50.8)),
    (-0.242, 0.7779, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2601592A/example-1")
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
