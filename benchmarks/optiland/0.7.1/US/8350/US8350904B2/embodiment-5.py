"""US8350904B2/embodiment-5: microscope objective, 14 elements, 17.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 17.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.6639, 6.2002, (1.673, 38.15)),  # 1: stop
    (89.4578, 2.8792, (1.51633, 64.14)),
    (49.4408, 0.4711, None),
    (23.1951, 6.7506, (1.43875, 94.93)),
    (-269.0801, 2.2529, (1.6779, 55.34)),  # 5
    (13.4674, 8.0005, None),
    (-17.6631, 1.4623, (1.6134, 44.27)),
    (75.1969, 6.0817, (1.43875, 94.93)),
    (-20.5004, 0.1, None),
    (23.158, 11.1972, (1.43875, 94.93)),  # 10
    (-16.3, 1.5162, (1.7725, 49.6)),
    (-93.3973, 0.1237, None),
    (42.3002, 6.8945, (1.43875, 94.93)),
    (-24.5253, 1.1724, (1.6134, 44.27)),
    (25.8669, 9.1035, (1.497, 81.54)),  # 15
    (-24.4853, 0.9221, None),
    (24.4816, 4.4545, (1.56907, 71.3)),
    (60.6772, 0.2919, None),
    (10.3743, 8.1166, (1.6779, 55.34)),
    (6.9771, 5.7708, (1.83481, 42.71)),  # 20
    (7.0516, 1.1279, None),
    (INF, 0.17, (1.521, 56.02)),
    (INF, 0.0001, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8350904B2/embodiment-5")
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
