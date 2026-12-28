"""US4728179A/master-lens: camera lens, 6 elements, 51.84 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 51.84 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.79, 4.5, (1.78472, 25.68)),  # 1
    (130.283, 0.15, None),
    (21.458, 6.59, (1.60311, 60.7)),
    (349.306, 1.3, (1.78472, 25.71)),
    (14.989, 6.97, None),  # 5
    (INF, 6.03, None),  # 6: stop
    (-15.134, 1.65, (1.72825, 28.46)),
    (-490.538, 5.6, (1.8061, 40.95)),
    (-20.316, 0.15, None),
    (246.577, 3.23, (1.8061, 40.95)),  # 10
    (-48.685, 37.8561, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4728179A/master-lens")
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
