"""US6246833B1/example-1: camera lens, 12 elements, 98.811 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 98.811 / 2.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.31, 7.72, (1.60311, 60.6)),  # 1
    (-142.343, 0.15, None),
    (46.979, 8.6, (1.48749, 70.2)),
    (-70.36, 1.85, (1.834, 37.2)),
    (93.869, 0.15, None),  # 5
    (46.984, 5.02, (1.48749, 70.2)),
    (376.053, 1.62, None),
    (257.987, 1.4, (1.7495, 35.3)),
    (22.692, 4.8, None),
    (-61.296, 1.4, (1.51742, 52.4)),  # 10
    (26.68, 4.49, (1.84666, 23.8)),
    (425.16, 18.82, None),
    (INF, 3.0, None),  # 13: stop
    (INF, 18.09, None),
    (202.342, 4.14, (1.6968, 55.5)),  # 15
    (-50.157, 2.71, None),
    (77.498, 7.71, (1.7725, 49.6)),
    (-28.063, 1.6, (1.80518, 25.4)),
    (418.31, 5.55, None),
    (-74.49, 8.28, (1.84666, 23.8)),  # 20
    (-21.527, 1.6, (1.834, 37.2)),
    (323.565, 52.3112, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6246833B1/example-1")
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
