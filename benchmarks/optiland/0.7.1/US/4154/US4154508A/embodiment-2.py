"""US4154508A/embodiment-2: telephoto lens, 6 elements, 300 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 300 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (106, 11.0, (1.48606, 81.9)),  # 1
    (-151, 4.0, None),
    (-144, 3.0, (1.744, 44.9)),
    (130, 12.0, (1.6393, 45)),
    (650, 1.0, None),  # 5
    (95, 7.7, (1.48606, 81.9)),
    (878.8, 69.3, None),
    (INF, 50.0, None),  # 8: stop
    (-43, 1.0, (1.62041, 60.3)),
    (150, 3.5, (1.62004, 36.3)),  # 10
    (-104.82, 70.0535, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4154508A/embodiment-2")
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
