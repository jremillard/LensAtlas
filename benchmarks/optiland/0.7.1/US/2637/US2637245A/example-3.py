"""US2637245A/example-3: eyepiece, 5 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-133.1, 9.88, (1.7283, 28.3)),  # 1: stop
    (120.8, 19.76, None),
    (-198, 25.93, (1.5163, 64)),
    (-61.7, 0.25, None),
    (142.3, 24.7, (1.5163, 64)),  # 5
    (-271.7, 0.25, None),
    (-819.4, 12.35, (1.7283, 28.3)),
    (185.7, 28.4, (1.6204, 60.3)),
    (-138.3, 136.2414, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2637245A/example-3")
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
