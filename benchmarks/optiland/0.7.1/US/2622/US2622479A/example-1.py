"""US2622479A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.84, 5.0, (1.6427, 58)),  # 1
    (215, 0.35, None),
    (30.23, 6.6, (1.6427, 58)),
    (60.96, 6.4, (1.5016, 56.5)),
    (INF, 4.6, (1.6726, 32.3)),  # 5
    (20.38, 12.18, None),
    (INF, 17.42, None),  # 7: stop
    (71.63, 3.3, (1.6979, 31.1)),
    (221.8, 40.7102, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2622479A/example-1")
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
