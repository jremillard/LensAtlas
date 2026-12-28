"""US9229215B2/table-1: eyepiece, 11 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-86.74, 0.9, (1.51742, 52.212)),  # 1: stop
    (31.95, 0.23, None),
    (15.52, 8.2, (1.8042, 46.486)),
    (INF, 1.6, (1.7495, 35.237)),
    (10.27, 3.17, None),  # 5
    (53.87, 3.1, (1.80518, 25.432)),
    (-19.63, 0.9, (1.497, 81.609)),
    (INF, 5.48, None),
    (-10.5, 4.57, (1.7725, 49.615)),
    (-12.42, 8.64, None),  # 10
    (-47.94, 1.15, (1.80518, 25.432)),
    (19.86, 10.73, (1.6516, 58.597)),
    (-19.86, 0.23, None),
    (23.28, 5.25, (1.8042, 46.486)),
    (-164.35, 0.23, None),  # 15
    (13.88, 4.55, (1.7725, 49.615)),
    (137, 0.91, (1.76182, 26.517)),
    (16.24, 7.7977, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US9229215B2/table-1")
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
