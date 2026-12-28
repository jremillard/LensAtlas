"""US2760406A/example-1: camera lens, 4 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.567, 14.0, (1.691, 54.8)),  # 1
    (434.01, 11.0, None),
    (-100, 5.0, (1.64831, 33.8)),
    (27.384, 9.3, None),
    (INF, 2.0, None),  # 5: stop
    (77.179, 24.0, (1.691, 54.8)),
    (-23.714, 5.0, (1.60729, 49.2)),
    (-69.783, 69.0185, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2760406A/example-1")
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
