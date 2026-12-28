"""US3451745A/example-1: camera lens, 7 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (110, 10.0, (1.80416, 46.6)),  # 1
    (588.748, 0.2, None),
    (51.6, 14.5, (1.79446, 45.4)),
    (100.426, 3.5, None),
    (119, 3.0, (1.71736, 29.5)),  # 5
    (32.792, 16.0, None),
    (INF, 16.5, None),  # 7: stop
    (-36.5, 2.0, (1.68893, 31.1)),
    (131.5, 20.0, (1.77252, 49.6)),
    (-56.806, 0.2, None),  # 10
    (-160, 8.5, (1.77252, 49.6)),
    (-74.352, 0.2, None),
    (122, 9.5, (1.77252, 49.6)),
    (2092.573, 63.4373, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3451745A/example-1")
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
