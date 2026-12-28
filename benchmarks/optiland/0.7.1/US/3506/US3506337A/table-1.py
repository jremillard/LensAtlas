"""US3506337A/table-1: zoom lens, 11 elements, 85 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 85 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3000, 1.5, (1.6668, 33.1)),  # 1
    (91.64, 1.5, None),
    (101.2, 4.5, (1.61405, 55.1)),
    (4545.063, 0.1, None),
    (102, 5.0, (1.6228, 56.9)),  # 5
    (-746.474, 2.0, None),
    (-145, 1.0, (1.51633, 64.1)),
    (127.275, 2.5, None),
    (-350, 1.0, (1.64, 60.2)),
    (43.86, 3.0, (1.74077, 27.7)),  # 10
    (104.599, 68.5, None),
    (-50, 2.0, (1.66446, 35.9)),
    (-72.889, 0.1, None),
    (350, 4.0, (1.51633, 64.1)),
    (-68.458, 0.1, None),  # 15
    (53, 5.3, (1.62041, 60.3)),
    (-152.064, 15.0, None),  # 17: stop
    (-45.2, 2.5, (1.64769, 33.9)),
    (53.698, 18.5, None),
    (1000, 5.0, (1.58913, 61.2)),  # 20
    (-46.238, 111.7386, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3506337A/table-1")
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
