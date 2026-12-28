"""US4852984A/example-10: telephoto lens, 10 elements, 295 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 295 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (182.888, 30.0, (1.43387, 95.1)),  # 1
    (-475.747, 1.08, None),
    (123.033, 19.8, (1.43387, 95.1)),
    (350.757, 10.2, None),
    (-744.375, 7.05, (1.65412, 39.7)),  # 5
    (239.522, 22.0, None),
    (98.022, 23.33, (1.497, 81.6)),
    (611.425, 0.75, None),
    (64.443, 6.75, (1.6968, 55.5)),
    (49.038, 31.5, None),  # 10
    (4164.527, 9.0, (1.84666, 23.9)),
    (-184.043, 3.75, (1.6134, 43.8)),
    (73.948, 54.3, None),
    (-47.659, 6.6, (1.65412, 39.7)),  # 14: stop
    (-223.545, 12.74, (1.618, 63.4)),  # 15
    (-56.561, 0.23, None),
    (124.338, 8.25, (1.618, 63.4)),
    (-388.653, 90.8742, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4852984A/example-10")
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
