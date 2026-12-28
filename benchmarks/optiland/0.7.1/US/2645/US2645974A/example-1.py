"""US2645974A/example-1: camera lens, 6 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.603, 0.068, (1.5638, 60.7)),  # 1
    (2.595, 0.005, None),
    (0.472, 0.098, (1.6237, 47)),
    (-3, 0.024, (1.5955, 39.2)),
    (0.323, 0.05, None),  # 5
    (INF, 0.05, None),  # 6: stop
    (-0.331, 0.017, (1.5785, 41.7)),
    (0.798, 0.124, (1.6204, 60.3)),
    (-0.428, 0.004, None),
    (INF, 0.09, (1.6204, 60.3)),  # 10
    (-0.866, 0.8002, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2645974A/example-1")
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
