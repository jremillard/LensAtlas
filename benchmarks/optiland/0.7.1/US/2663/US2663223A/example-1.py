"""US2663223A/example-1: zoom lens, 10 elements, 230 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 230 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (182.7, 7.85, (1.623, 36)),  # 1
    (80.29, 28.0, (1.572, 57.7)),
    (INF, 112.75, None),
    (357, 5.14, (1.572, 57.7)),
    (40.64, 14.19, (1.623, 39.6)),  # 5
    (77.84, 27.46, None),
    (-77.84, 14.19, (1.623, 39.6)),
    (-40.64, 5.14, (1.572, 57.7)),
    (-357, 112.75, None),  # 9: stop
    (INF, 28.0, (1.572, 57.7)),  # 10
    (-80.29, 7.85, (1.623, 36)),
    (-182.7, 2.5, None),
    (142.1, 34.5, (1.517, 60.6)),
    (-99.4, 7.37, (1.7, 30.3)),
    (-261.2, 207.4672, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2663223A/example-1")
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
