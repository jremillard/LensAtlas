"""US6166861A/table-1: eyepiece, 5 elements, 20 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-141.075, 4.967, (1.58913, 61.2)),  # 1: stop
    (-24.089, 3.368, None),
    (-35.537, 2.396, (1.78472, 25.4)),
    (30.822, 0.0, None),
    (30.822, 8.048, (1.58913, 61.2)),  # 5
    (-30.822, 0.516, None),
    (50.228, 4.287, (1.58913, 61.2)),
    (-151.866, 0.516, None),
    (23.117, 5.549, (1.58913, 61.2)),
    (INF, 14.3261, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6166861A/table-1")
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
