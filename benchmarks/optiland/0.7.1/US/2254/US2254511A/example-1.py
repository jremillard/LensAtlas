"""US2254511A/example-1: camera lens, 8 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.4, 9.8, (1.6202, 60.3)),  # 1
    (756.8, 0.24, None),
    (38.16, 11.1, (1.7015, 41.1)),
    (79, 8.4, (1.445, 68.4)),
    (-850, 2.0, (1.7219, 28.1)),  # 5
    (25.45, 8.5, None),
    (INF, 5.0, None),  # 7: stop
    (-740, 8.0, (1.6385, 55.5)),
    (-80, 1.2, (1.515, 50)),
    (58, 20.0, (1.6689, 48.8)),  # 10
    (-23.6, 2.6, (1.6102, 56.5)),
    (-106.94, 46.0395, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2254511A/example-1")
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
