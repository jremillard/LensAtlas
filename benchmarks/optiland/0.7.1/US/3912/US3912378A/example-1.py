"""US3912378A/example-1: microscope objective, 10 elements, 1.753 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.753 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.239, 1.47, (1.56444, 43.78)),  # 1: stop
    (-7.328, 0.98, (1.45609, 58.4)),
    (7.852, 2.29, (1.57957, 53.75)),
    (-6.435, 0.62, None),
    (6.645, 0.5, (1.6134, 45.84)),  # 5
    (3.518, 2.75, (1.43389, 95.2)),
    (-4.68, 0.5, (1.6134, 43.84)),
    (-59.153, 0.32, None),
    (3.2, 2.57, (1.43389, 95.2)),
    (-4.75, 0.51, (1.58904, 53.33)),  # 10
    (180.954, 0.13, None),
    (1.415, 0.98, (1.43389, 95.2)),
    (2.249, 0.025, None),
    (0.785, 0.82, (1.52542, 64.55)),
    (INF, 0.1732, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3912378A/example-1")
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
