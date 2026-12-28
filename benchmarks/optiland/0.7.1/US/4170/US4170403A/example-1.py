"""US4170403A/example-1: camera lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4169, 0.0423, (1.5163, 64.1)),  # 1
    (0.4143, 0.254, None),
    (0.7614, 0.3386, (1.757, 47.9)),
    (-1.339, 0.04976, None),
    (INF, 0.09694, None),  # 5: stop
    (-0.58, 0.0705, (1.7407, 27.8)),
    (1.4698, 0.0372, None),
    (-0.8472, 0.0592, (1.6968, 55.5)),
    (-0.5243, 0.0028, None),
    (-13.986, 0.0874, (1.713, 53.9)),  # 10
    (-0.6324, 1.1161, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4170403A/example-1")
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
