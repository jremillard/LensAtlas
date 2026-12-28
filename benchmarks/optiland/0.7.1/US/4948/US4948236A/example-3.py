"""US4948236A/example-3: camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.183, 7.93, (1.65844, 50.9)),  # 1
    (73.163, 2.51, (1.72825, 28.5)),
    (40.535, 7.858, None),
    (INF, 4.232, None),  # 4: stop
    (-244.35, 2.51, (1.72825, 28.5)),  # 5
    (45.663, 3.59, None),
    (62.808, 6.26, (1.8061, 40.9)),
    (-97.182, 76.2919, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4948236A/example-3")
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
