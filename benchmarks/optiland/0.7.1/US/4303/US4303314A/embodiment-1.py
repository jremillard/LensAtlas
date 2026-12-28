"""US4303314A/embodiment-1: camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (41, 5.3, (1.61272, 58.6)),  # 1
    (298.19, 0.75, None),
    (29.92, 9.8, (1.62041, 60.3)),
    (71.72, 1.8, None),
    (149.221, 4.5, (1.71736, 29.5)),  # 5
    (19.836, 7.2, None),
    (INF, 22.2, None),  # 7: stop
    (71, 2.0, (1.74077, 27.7)),
    (227.07, 40.2504, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4303314A/embodiment-1")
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
