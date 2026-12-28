"""US3774991A/example-3: telephoto lens, 5 elements, 800 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 800 / 8

ROWS = [  # radius, thickness, index
    (300, 13.0, 1.48614),  # 1
    (-430, 7.3, None),
    (-382.5, 7.5, 1.61266),
    (310, 1.5, None),
    (292, 10.0, 1.56953),  # 5
    (-1654.4, 190.0, None),
    (INF, 245.0, None),  # 7: stop
    (-150, 2.0, 1.51885),
    (INF, 5.0, 1.62399),
    (-233.27, 241.8882, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3774991A/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
