"""US6154324A/embodiment-1: camera lens, 9 elements, 123.09 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 123.09 / 3.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.35, 5.28, (1.7859, 44.2)),  # 1
    (163.546, 4.44, None),
    (30.938, 5.93, (1.618, 63.4)),
    (59.5, 2.1, (1.54072, 47.2)),
    (19.92, 15.72, None),  # 5
    (-6450, 3.64, (1.48749, 70.2)),
    (-44.59, 3.32, None),
    (-24.14, 3.92, (1.64769, 33.8)),
    (-2559.81, 8.3, (1.734, 51.5)),
    (-28.36, 1.5, None),  # 10
    (INF, 2.5, None),  # 11: stop
    (242.198, 2.1, (1.7725, 49.6)),
    (57.5, 2.35, None),
    (315.412, 2.3, (1.6779, 55.3)),
    (98.849, 16.03, None),  # 15
    (94.754, 5.0, (1.7859, 44.2)),
    (-540, 76.0037, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6154324A/embodiment-1")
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
