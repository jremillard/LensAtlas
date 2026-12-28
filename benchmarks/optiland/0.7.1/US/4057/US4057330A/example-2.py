"""US4057330A/example-2: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.63, 5.407, (1.62041, 60.3)),  # 1
    (300.296, 0.444, None),
    (28.778, 9.63, (1.62041, 60.3)),
    (61.593, 2.074, None),
    (157.876, 3.481, (1.7847, 26.1)),  # 5
    (-58.637, 1.111, (1.74, 28.2)),
    (19.616, 5.0, None),
    (INF, 20.704, None),  # 8: stop
    (62.222, 1.63, (1.72825, 28.3)),
    (186.713, 44.0867, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4057330A/example-2")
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
