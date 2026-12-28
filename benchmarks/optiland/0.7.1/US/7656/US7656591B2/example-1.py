"""US7656591B2/example-1: camera lens, 9 elements, 41.2 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 41.2 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.752, 3.0, (1.83481, 42.72)),  # 1
    (32.115, 5.7, None),
    (130, 4.1, (1.75692, 31.59)),
    (-492.062, 1.0, None),
    (138.964, 2.4, (1.49782, 82.56)),  # 5
    (19.308, 16.0, None),
    (42.141, 4.6, (1.788, 47.38)),
    (-310.529, 2.4, (1.56732, 42.72)),
    (73.8, 6.5, None),
    (80.318, 6.0, (1.618, 63.38)),  # 10
    (-37.349, 1.0, None),
    (INF, 4.5, None),  # 12: stop
    (-28.492, 9.2, (1.71736, 29.52)),
    (70.877, 1.9, None),
    (-95.52, 3.2, (1.48749, 70.45)),  # 15
    (-25.721, 0.1, None),
    (270.998, 3.4, (1.804, 46.58)),
    (-59.752, 56.4995, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7656591B2/example-1")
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
