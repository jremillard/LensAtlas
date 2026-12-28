"""US4176913A/example-2: camera lens, 10 elements, 200 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 200 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (200, 14.0, (1.50032, 81.9)),  # 1
    (-540, 0.3, None),
    (112.869, 15.5, (1.50032, 81.9)),
    (-600, 0.65, None),
    (-480, 5.0, (1.7552, 27.5)),  # 5
    (431.735, 41.201, None),
    (-386, 7.5, (1.79504, 28.4)),
    (-125, 2.6, (1.4645, 65.8)),
    (286.185, 21.5, None),
    (-161.181, 3.4, (1.4645, 65.8)),  # 10
    (67.815, 22.912, None),
    (171, 6.5, (1.6935, 53.6)),
    (-131.975, 2.0, None),
    (-213, 2.0, (1.59507, 35.6)),
    (61, 11.0, (1.6968, 55.6)),  # 15
    (-193.237, 11.1, None),
    (INF, 10.9, None),  # 17: stop
    (-130, 3.0, (1.4645, 65.8)),
    (-311.705, 63.5967, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4176913A/example-2")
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
