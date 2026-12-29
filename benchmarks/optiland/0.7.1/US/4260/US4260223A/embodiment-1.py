"""US4260223A/embodiment-1: camera lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (93.082, 6.818, (1.77279, 49.4)),  # 1
    (-1091.818, 0.182, None),
    (34.545, 6.818, (1.713, 53.9)),
    (57.109, 1.909, None),
    (163.636, 1.909, (1.61293, 36.9)),  # 5
    (29.252, 7.483, None),
    (INF, 5.818, None),  # 7: stop
    (-40.555, 1.909, (1.69895, 30)),
    (545.455, 14.636, (1.74443, 49.4)),
    (-45.455, 0.182, None),  # 10
    (345.538, 6.818, (1.79668, 45.4)),
    (-225.162, 77.1934, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4260223A/embodiment-1")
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
