"""US9488818B2/table-1: microscope objective, 12 elements, 1.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (-3.4063, 1.63, (1.7231, 29.28)),  # 1: stop
    (-2.9981, 3.02, (1.48914, 70.22)),
    (-7.5673, 11.4, None),
    (-6.8144, 1.2, (1.71616, 53.61)),
    (49.9259, 3.5, (1.43985, 94.49)),  # 5
    (-6.4431, 2.6, None),
    (-219.3625, 1.2, (1.88815, 40.52)),
    (8.6799, 3.5, (1.43985, 94.49)),
    (-15.8532, 0.2, None),
    (84.8967, 1.2, (1.64133, 42.2)),  # 10
    (8.964, 4.0, (1.59447, 67.97)),
    (-35.6488, 0.25, None),
    (11.1549, 6.0, (1.57098, 70.93)),
    (-9.6161, 1.2, (1.80811, 46.32)),
    (-20.9134, 0.2, None),  # 15
    (7.7848, 3.5, (1.43985, 94.49)),
    (-257.5265, 0.2, None),
    (2.453, 3.15, (1.57098, 70.93)),
    (INF, 0.53, (1.62068, 49.54)),
    (INF, 0.1772, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US9488818B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
