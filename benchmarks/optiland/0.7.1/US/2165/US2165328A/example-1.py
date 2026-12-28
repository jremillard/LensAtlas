"""US2165328A/example-1: camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4  # the stop is behind it, no result depends on that
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (30, 5.0, (1.62, 60.4)),  # 1
    (386, 5.52, None),
    (-77.7, 3.72, (1.575, 41.4)),
    (25.9, 6.88, None),  # 4: stop
    (81.2, 7.99, (1.637, 56.1)),  # 5
    (-20.9, 2.0, (1.523, 50.5)),
    (-113.7, 81.2438, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2165328A/example-1")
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
