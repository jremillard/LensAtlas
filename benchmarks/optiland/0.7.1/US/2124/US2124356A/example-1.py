"""US2124356A/example-1: camera lens, 7 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.2, 10.8, (1.6369, 56)),  # 1
    (309.2, 0.52, None),
    (38.36, 12.1, (1.6707, 47.4)),
    (107.22, 7.8, (1.4644, 66)),
    (-269.2, 2.0, (1.689, 30.9)),  # 5
    (23.68, 12.32, None),
    (INF, 4.08, None),  # 7: stop
    (207, 22.7, (1.6574, 50.8)),
    (-23.4, 3.6, (1.54832, 53.3)),
    (57, 8.0, (1.6574, 50.8)),  # 10
    (-224.2, 41.193, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2124356A/example-1")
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
