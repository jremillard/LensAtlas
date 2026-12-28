"""US2116264A/example-1: wide-angle lens, 5 elements, 194.5 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 194.5 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.15, 14.33, (1.6202, 60.4)),  # 1
    (54.15, 0.06, None),
    (29.45, 1.61, (1.7174, 29.5)),
    (23.75, 21.06, None),
    (INF, 19.5, None),  # 5: stop
    (-23.75, 1.61, (1.7174, 29.5)),
    (-29.45, 0.06, None),
    (-55.65, 6.2, (1.6202, 60.4)),
    (-44.05, 0.06, None),
    (-47.9, 10.7, (1.6202, 60.4)),  # 10
    (-38.95, 152.9768, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2116264A/example-1")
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
