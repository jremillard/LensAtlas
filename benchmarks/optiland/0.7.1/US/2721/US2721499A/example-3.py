"""US2721499A/example-3: wide-angle lens, 8 elements, 100 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (138.19, 3.4, (1.5038, 66.7)),  # 1
    (73.8, 17.8, None),
    (162.28, 3.4, (1.48697, 70.3)),
    (74.64, 56.2, None),
    (76.38, 40.1, (1.7205, 50.3)),  # 5
    (33.62, 18.2, (1.60739, 51)),
    (-267.23, 3.4, None),
    (INF, 3.0, None),  # 8: stop
    (-346.44, 3.9, (1.56993, 57.5)),
    (41.93, 34.3, (1.625, 59)),  # 10
    (-31.48, 19.6, (1.71966, 29.3)),
    (-76.36, 69.6, None),
    (-55.28, 12.5, (1.642, 58.1)),
    (-93.62, 20.4925, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2721499A/example-3")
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
