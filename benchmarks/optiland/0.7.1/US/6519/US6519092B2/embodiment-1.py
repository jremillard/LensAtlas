"""US6519092B2/embodiment-1: microscope objective, 16 elements, 3.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.172, 3.0, (1.80518, 25.46)),  # 1: stop
    (204.674, 2.6, (1.8044, 39.59)),
    (4.801, 3.4, None),
    (-4.823, 5.0, (1.8044, 39.59)),
    (238.404, 5.2, (1.56907, 71.3)),  # 5
    (-8.784, 0.15, None),
    (-25.246, 1.0, (1.52682, 51.35)),
    (48.478, 6.3, (1.43385, 95.25)),
    (-11.816, 1.6, (1.61266, 44.41)),
    (-18.671, 0.1, None),  # 10
    (28.664, 8.0, (1.43385, 95.25)),
    (-14.802, 1.1, (1.61266, 44.41)),
    (-47.671, 0.15, None),
    (16.266, 9.4, (1.43385, 95.25)),
    (-20.048, 1.0, (1.61266, 44.41)),  # 15
    (84.754, 0.15, None),
    (13.453, 6.8, (1.56907, 71.3)),
    (-34.23, 1.0, (1.60342, 38.03)),
    (27.891, 0.1, None),
    (7.247, 3.75, (1.56907, 71.3)),  # 20
    (13.716, 0.1, None),
    (3.716, 3.6, (2.02204, 29.06)),
    (1.332, 0.65, (1.51823, 58.9)),
    (INF, 0.2107, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6519092B2/embodiment-1")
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
