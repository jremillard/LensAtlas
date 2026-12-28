"""US7636205B2/example-1: wide-angle lens, 4 elements, 3.58 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.58 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.63, 0.65, (1.56883, 56.3)),  # 1
    (12.251, 0.2, None),
    (5.013, 1.6, (1.84666, 23.8)),
    (-75.423, 0.36, None),
    (INF, 0.22, None),  # 5: stop
    (-3.071, 1.82, (1.83481, 42.7)),
    (-3.001, 0.15, None),
    (4.81, 1.92, (1.83481, 42.7)),
    (12.774, 2.4654, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7636205B2/example-1")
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
