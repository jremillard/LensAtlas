"""US4852984A/example-1: camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.32, 8.3, (1.60311, 60.7)),  # 1
    (-909.54, 0.18, None),
    (62.01, 8.83, (1.6968, 55.5)),
    (190.63, 0.18, None),
    (44.91, 10.67, (1.744, 44.8)),  # 5
    (99.45, 1.19, None),
    (125.98, 1.78, (1.80518, 25.4)),
    (32.33, 9.72, None),
    (1066.72, 1.78, (1.5725, 57.8)),
    (47.61, 5.93, None),  # 10
    (-138.94, 1.78, (1.62606, 39.2)),  # 11: stop
    (118.52, 5.93, (1.76182, 26.6)),
    (-347.51, 20.18, None),
    (-38.9, 2.37, (1.7552, 27.5)),
    (-592.62, 7.11, (1.7725, 49.6)),  # 15
    (-56.84, 0.24, None),
    (-254.19, 4.95, (1.7859, 44.2)),
    (-64.89, 0.24, None),
    (66.72, 6.62, (1.6968, 55.5)),
    (642.71, 47.0002, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4852984A/example-1")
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
