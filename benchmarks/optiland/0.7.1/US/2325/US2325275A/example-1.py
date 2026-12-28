"""US2325275A/example-1: wide-angle lens, 5 elements, 100 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.44, 4.4, (1.6109, 57.2)),  # 1
    (19.72, 0.8, None),
    (21.1, 1.97, (1.6109, 57.2)),
    (25.1, 0.95, None),
    (13.08, 0.69, (1.72, 29.3)),  # 5
    (10.87, 7.4, None),
    (INF, 8.74, None),  # 7: stop
    (-10.87, 0.65, (1.72, 29.3)),
    (-13.14, 1.51, None),
    (-26.34, 7.87, (1.6109, 57.2)),  # 10
    (-18.04, 79.8477, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2325275A/example-1")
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
