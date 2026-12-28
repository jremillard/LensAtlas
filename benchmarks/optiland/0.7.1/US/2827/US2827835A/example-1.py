"""US2827835A/example-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (137.2, 15.6, (1.5256, 54.6)),  # 1
    (-66.71, 3.9, (1.72, 29.3)),
    (-161.1, 73.4, None),
    (INF, 22.4, None),  # 4: stop
    (52.82, 13.2, (1.6968, 56.2)),  # 5
    (-491.1, 6.5, None),
    (259.9, 5.2, (1.72, 29.3)),
    (23.35, 13.0, (1.5725, 42.5)),
    (-158.7, 5.5, None),
    (-53.33, 1.3, (1.8037, 41.8)),  # 10
    (440, 8.6028, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2827835A/example-1")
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
