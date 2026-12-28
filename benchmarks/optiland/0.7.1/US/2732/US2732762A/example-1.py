"""US2732762A/example-1: camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.24, 10.2, (1.69467, 55)),  # 1
    (1496.2, 6.0, None),
    (-76.08, 2.8, (1.62588, 35.6)),
    (33.47, 4.4, None),
    (INF, 3.0, None),  # 5: stop
    (-668.34, 2.3, (1.52944, 51.8)),
    (40.39, 9.5, (1.69467, 55)),
    (-51.58, 81.4983, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2732762A/example-1")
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
