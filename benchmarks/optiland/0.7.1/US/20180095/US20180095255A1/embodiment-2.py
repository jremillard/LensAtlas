"""US20180095255A1/embodiment-2: camera lens, 7 elements, -115.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = -115.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (209.265, 1.35, (1.883, 40.76)),  # 1: stop
    (44.272, 5.67, (1.5927, 35.31)),
    (-71.835, 4.54, None),
    (-89.518, 1.45, (1.741, 52.64)),
    (41.92, 7.93, (1.6134, 44.27)),  # 5
    (-34.914, 1.8, (1.816, 46.62)),
    (140.73, 0.61, None),
    (55.318, 5.83, (1.72439, 32.05)),
    (-258.601, 1.6, (1.95906, 17.47)),
    (231.783, -120.5303, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20180095255A1/embodiment-2")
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
