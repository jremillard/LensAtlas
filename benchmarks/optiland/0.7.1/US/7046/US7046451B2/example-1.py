"""US7046451B2/example-1: microscope objective, 15 elements, 3.33 mm. Optiland 0.7.1.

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
    (11.342, 3.4, (1.84666, 23.8)),  # 1: stop
    (-20.8, 1.0, (1.7725, 49.6)),
    (6.584, 4.45, None),
    (-5.9, 2.65, (1.804, 46.6)),
    (48.082, 6.1, (1.603, 65.4)),  # 5
    (-9.002, 0.15, None),
    (-21.365, 1.0, (1.65412, 39.7)),
    (129.879, 4.1, (1.43385, 95.2)),
    (-17, 0.89, None),
    (103.612, 5.6, (1.43385, 95.2)),  # 10
    (-16.2, 1.0, (1.65412, 39.7)),
    (-34.108, 0.15, None),
    (17.778, 10.4, (1.43385, 95.2)),
    (-17, 1.0, (1.72047, 34.7)),
    (-331.735, 0.15, None),  # 15
    (15.9, 11.0, (1.56907, 71.3)),
    (-16.326, 1.0, (1.62004, 36.3)),
    (38.045, 0.15, None),
    (8.761, 5.0, (1.5924, 68.3)),
    (23.274, 0.1, None),  # 20
    (3.827, 3.85, (2.0033, 28.3)),
    (2.243, 0.75, (1.51823, 58.9)),
    (INF, 0.1996, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7046451B2/example-1")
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
