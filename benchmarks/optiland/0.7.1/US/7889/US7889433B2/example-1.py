"""US7889433B2/example-1: microscope objective, 16 elements, 3.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.761, 3.7, (1.57501, 41.5)),  # 1: stop
    (-36.446, 4.4, (1.603, 65.4)),
    (4.496, 2.9, None),
    (-3.708, 4.6, (1.64, 60.1)),
    (28.987, 5.9, (1.49782, 82.5)),  # 5
    (-7.409, 0.2, None),
    (-46.225, 1.0, (1.816, 46.6)),
    (13.585, 4.5, (1.43385, 95.2)),
    (-20.792, 1.1, (1.816, 46.6)),
    (-27.985, 0.6, None),  # 10
    (26.536, 6.9, (1.43385, 95.2)),
    (-11.17, 1.2, (1.755, 52.3)),
    (-17.111, 0.2, None),
    (13.417, 9.05, (1.43385, 95.2)),
    (-17.16, 1.0, (1.816, 46.6)),  # 15
    (636.078, 0.2, None),
    (11.96, 8.85, (1.49782, 82.5)),
    (-13.457, 1.0, (1.51742, 52.4)),
    (63.897, 0.15, None),
    (6.681, 2.75, (1.5924, 68.3)),  # 20
    (12.431, 0.1, None),
    (2.921, 2.82, (1.83481, 42.7)),
    (1.051, 0.63, (1.4585, 67.8)),
    (10, 0.3026, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7889433B2/example-1")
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
