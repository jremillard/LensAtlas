"""US4770516A/example-5: camera lens, 9 elements, 100.12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100.12 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (64, 4.45, (1.7859, 44.2)),  # 1
    (727.416, 3.29, None),
    (31.747, 5.11, (1.8061, 40.9)),
    (66.762, 2.0, None),
    (130.32, 1.5, (1.80518, 25.4)),  # 5
    (26.047, 5.415, None),
    (INF, 5.415, None),  # 7: stop
    (-24.94, 1.8, (1.68893, 31.1)),
    (-403.219, 5.26, (1.744, 44.7)),
    (-34.018, 0.15, None),  # 10
    (244.668, 4.15, (1.72, 42)),
    (-57, 2.5, None),
    (-1351.297, 3.31, (1.80518, 25.4)),
    (-68.597, 4.65, None),
    (-55.555, 1.5, (1.8061, 40.9)),  # 15
    (46.035, 11.41, None),
    (51.387, 5.52, (1.51633, 64.1)),
    (-370, 47.1644, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4770516A/example-5")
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
