"""US2348667A/example-1: camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.797, 0.0698, (1.644, 48.3)),  # 1
    (INF, 0.0031, None),
    (0.3874, 0.1037, (1.644, 48.3)),
    (-2.281, 0.0308, (1.579, 41.2)),
    (0.4107, 0.077, None),  # 5
    (-1.081, 0.0308, (1.749, 27.8)),
    (0.3916, 0.02506, None),
    (INF, 0.02004, None),  # 8: stop
    (-2.053, 0.0308, (1.529, 51.6)),
    (0.4667, 0.1037, (1.644, 48.3)),  # 10
    (-1.466, 0.0031, None),
    (1.222, 0.0821, (1.644, 48.3)),
    (-0.6464, 0.6732, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2348667A/example-1")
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
