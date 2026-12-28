"""US2391209A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.581, 0.0689, (1.644, 48.3)),  # 1
    (1.841, 0.003, None),
    (0.3802, 0.1023, (1.644, 48.3)),
    (-1.607, 0.0304, (1.621, 36.1)),
    (0.2597, 0.0785, None),  # 5
    (INF, 0.0785, None),  # 6: stop
    (-0.2947, 0.0304, (1.651, 33.5)),
    (2.666, 0.0901, (1.644, 48.3)),
    (-0.3684, 0.003, None),
    (6.33, 0.0608, (1.644, 48.3)),  # 10
    (-0.8568, 0.7124, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2391209A/example-1")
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
