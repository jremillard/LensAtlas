"""US3023671A/example-2: camera lens, 7 elements, 1 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.539, 0.025, (1.62, 36.3)),  # 1
    (0.365, 0.161, (1.6779, 55.52)),
    (1.324, 0.003, None),
    (0.34, 0.078, (1.60323, 42.5)),
    (0.676, 0.021, (1.62004, 36.3)),  # 5
    (0.243, 0.082, None),
    (INF, 0.08, None),  # 7: stop
    (-0.321, 0.022, (1.6364, 35.4)),
    (0.77, 0.125, (1.6935, 53.5)),
    (-0.468, 0.003, None),  # 10
    (3.573, 0.053, (1.744, 44.9)),
    (-1.054, 0.6413, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3023671A/example-2")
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
