"""US2164028A/example-1: camera lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.506, 0.133, (1.603, 61)),  # 1
    (2.51, 0.003, None),
    (0.32, 0.107, (1.67, 47)),
    (0.77, 0.027, None),
    (1.271, 0.036, (1.689, 31)),  # 5
    (0.1986, 0.097, None),
    (INF, 0.09, None),  # 7: stop
    (-2.62, 0.036, (1.501, 57)),
    (0.287, 0.231, (1.67, 47)),
    (-0.356, 0.044, (1.673, 32)),  # 10
    (-0.855, 0.3801, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2164028A/example-1")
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
