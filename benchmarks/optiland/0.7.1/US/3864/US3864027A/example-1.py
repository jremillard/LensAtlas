"""US3864027A/example-1: telephoto lens, 5 elements, 1 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.22205, 0.02996, (1.48749, 70.1)),  # 1
    (-0.41049, 0.02693, None),
    (-0.31939, 0.01864, (1.7495, 35.2)),
    (-1.0941, 0.00506, None),
    (-1.72402, 0.02122, (1.5927, 35.6)),  # 5
    (INF, 0.2435, None),
    (INF, 0.11251, None),  # 7: stop
    (-0.12905, 0.00917, (1.651, 56.2)),
    (5.90492, 0.02928, None),
    (1.26755, 0.01305, (1.60342, 38)),  # 10
    (-0.24132, 0.2416, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3864027A/example-1")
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
