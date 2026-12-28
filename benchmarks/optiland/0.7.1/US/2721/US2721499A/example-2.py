"""US2721499A/example-2: wide-angle lens, 8 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.14, 3.7, (1.5038, 66.7)),  # 1
    (52.63, 13.2, None),
    (110.25, 3.7, (1.48697, 70.3)),
    (50.72, 35.0, None),
    (56.24, 29.3, (1.7205, 50.3)),  # 5
    (25.37, 13.3, (1.60739, 59.5)),
    (-194.92, 1.305, None),
    (INF, 3.395, None),  # 8: stop
    (-252.7, 2.8, (1.56993, 57.5)),
    (30.59, 23.7, (1.625, 53.3)),  # 10
    (-25.51, 18.2, (1.71966, 29.3)),
    (-57.38, 39.0, None),
    (-40.15, 9.8, (1.642, 58.1)),
    (-102.64, 49.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2721499A/example-2")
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
