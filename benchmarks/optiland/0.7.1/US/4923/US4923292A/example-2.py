"""US4923292A/example-2: camera lens, 8 elements, 50.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 50.01 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.748, 1.5, (1.62012, 49.6)),  # 1
    (28.608, 14.34, None),
    (26.525, 4.94, (1.6968, 55.5)),
    (197.685, 7.57, None),
    (18.425, 3.79, (1.5927, 35.3)),  # 5
    (13.55, 7.0, None),
    (INF, 5.06, None),  # 7: stop
    (-12.947, 1.3, (1.69895, 30.1)),
    (129.576, 5.05, (1.6968, 55.5)),
    (-17.827, 0.05, None),  # 10
    (67.312, 3.68, (1.79952, 42.2)),
    (-59.77, 0.65, None),
    (125.474, 1.3, (1.6935, 53.2)),
    (34.56, 3.72, None),
    (171.423, 3.0, (1.60323, 42.3)),  # 15
    (-90, 38.0237, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4923292A/example-2")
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
