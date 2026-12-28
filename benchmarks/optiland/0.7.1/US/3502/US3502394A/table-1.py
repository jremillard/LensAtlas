"""US3502394A/table-1: telephoto lens, 5 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4025, 0.044, (1.50977, 61.9)),  # 1
    (-2.8201, 0.0535, None),
    (-0.74505, 0.01, (1.71736, 29.5)),
    (1.6033, 0.001, None),
    (0.28222, 0.035, (1.48749, 70)),  # 5
    (3.4511, 0.2733, None),
    (INF, 0.0967, None),  # 7: stop
    (-0.1255, 0.005, (1.72916, 54.8)),
    (0.70126, 0.00876, None),
    (0.408, 0.01, (1.762, 40.3)),  # 10
    (-0.29247, 0.2495, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3502394A/table-1")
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
