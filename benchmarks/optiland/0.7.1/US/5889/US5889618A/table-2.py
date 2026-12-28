"""US5889618A/table-2: microscope objective, 5 elements, 10.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.0001, 1.5, (1.52, 58.9)),  # 1: stop
    (-23.4773, 10.8, None),
    (30.758, 2.8, (1.52, 70)),
    (-30.758, 14.5, None),
    (9.7082, 4.0, (1.5, 82.5)),  # 5
    (-17.9332, 2.85, (1.86, 23)),
    (71.922, 0.3, None),
    (6.5101, 5.45, (1.75, 52.3)),
    (9.0018, 2.6688, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5889618A/table-2")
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
