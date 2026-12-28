"""US2724994A/example-2: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.341, 2.624, (1.69895, 30.1)),  # 1
    (29.212, 6.998, (1.69347, 53.5)),
    (84.733, 0.125, None),
    (29.635, 11.597, (1.69895, 30.1)),
    (18.969, 6.27, None),  # 5
    (INF, 14.225, None),  # 6: stop
    (-17.908, 2.437, (1.76182, 26.5)),
    (-23.539, 0.25, None),
    (-111.38, 7.536, (1.62041, 60.3)),
    (-27.577, 69.6125, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2724994A/example-2")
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
