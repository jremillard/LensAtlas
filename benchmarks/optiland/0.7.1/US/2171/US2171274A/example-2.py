"""US2171274A/example-2: camera lens, 6 elements, 100 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.656273  # um
STOP = 8
EPD = 100 / 6.3

ROWS = [  # radius, thickness, index at the wavelength
    (25.02, 5.23, 1.56696),  # 1
    (-31.35, 1.18, 1.62064),
    (-321.15, 0.0, None),
    (22.85, 1.31, 1.61769),
    (32.88, 7.83, None),  # 5
    (-296.5, 2.16, 1.66596),
    (16.58, 2.32, None),
    (INF, 15.97, None),  # 8: stop
    (40.6, 3.26, 1.4649),
    (-32.5, 0.66, 1.66798),  # 10
    (-222.7, 45.1256, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2171274A/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
