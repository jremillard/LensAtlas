"""US2487749A/table-a: camera lens, 5 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5798, 0.0876, (1.61, 53.3)),  # 1
    (5.584, 0.0, None),
    (0.311, 0.1462, (1.61, 53.3)),
    (INF, 0.0277, (1.7, 30.3)),
    (0.2059, 0.1073, None),  # 5
    (INF, 0.1002, None),  # 6: stop
    (-0.2664, 0.1337, (1.613, 59.3)),
    (-0.3069, 0.0, None),
    (0.981, 0.0646, (1.613, 59.3)),
    (-3.327, 0.5276, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2487749A/table-a")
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
