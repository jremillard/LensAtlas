"""US2601367A/example-1: camera lens, 5 elements, 1 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.625, 0.07, (1.5882, 61.4)),  # 1
    (10, 0.002, None),
    (0.4545, 0.17, (1.5882, 61.4)),
    (0.6667, 0.038, None),
    (-1.8182, 0.06, (1.7181, 48.1)),  # 5
    (-0.3448, 0.035, (1.6502, 33.8)),
    (0.3077, 0.08, None),
    (INF, 0.08, None),  # 8: stop
    (0.7042, 0.065, (1.6544, 46.2)),
    (-0.9643, 0.5679, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2601367A/example-1")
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
