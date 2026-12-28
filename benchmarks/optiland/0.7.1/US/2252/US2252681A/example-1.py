"""US2252681A/example-1: camera lens, 7 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.2, 11.3, (1.573, 57.4)),  # 1
    (379.2, 1.9, None),
    (42, 13.9, (1.611, 57.2)),
    (214, 3.7, (1.605, 38.2)),
    (24.9, 7.8, None),  # 5
    (INF, 10.0, None),  # 6: stop
    (-27.4, 3.7, (1.689, 30.9)),
    (-73.1, 7.9, (1.744, 45.8)),
    (-37.8, 1.9, None),
    (INF, 3.8, (1.689, 30.9)),  # 10
    (60.8, 12.8, (1.744, 45.8)),
    (-68.3, 63.2696, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2252681A/example-1")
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
