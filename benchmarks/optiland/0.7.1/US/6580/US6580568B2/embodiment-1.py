"""US6580568B2/embodiment-1: telephoto lens, 7 elements, 292.35 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 292.35 / 5.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.7, 7.85, (1.48749, 70.2)),  # 1
    (-249.207, 0.3, None),
    (65.656, 8.22, (1.497, 81.6)),
    (-4951.776, 0.99, None),
    (-355.189, 3.1, (1.66998, 39.3)),  # 5
    (85.68, 30.51, None),
    (535.1, 2.6, (1.65412, 39.7)),
    (50.46, 9.63, None),
    (58, 3.81, (1.80518, 25.4)),
    (95, 20.25, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (2639.805, 4.44, (1.56732, 42.8)),
    (-75.123, 33.84, None),
    (-54.636, 2.3, (1.834, 37.2)),
    (-118.5, 116.6632, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6580568B2/embodiment-1")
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
