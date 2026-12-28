"""US4303314A/embodiment-3: telephoto lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.593, 5.0, (1.62041, 58.6)),  # 1
    (374.909, 0.963, None),
    (30, 9.778, (1.62041, 58.6)),
    (72.507, 1.778, None),
    (149.507, 5.556, (1.71736, 29.5)),  # 5
    (19.644, 11.85, None),
    (INF, 19.261, None),  # 7: stop
    (70.963, 1.926, (1.7847, 26.1)),
    (187.227, 36.3781, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4303314A/embodiment-3")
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
