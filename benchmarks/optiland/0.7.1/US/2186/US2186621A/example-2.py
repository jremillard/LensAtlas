"""US2186621A/example-2: camera lens, 8 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.16, 9.3, (1.6689, 48.8)),  # 1
    (322.58, 0.23, None),
    (35.86, 11.1, (1.6689, 48.8)),
    (77.31, 7.4, (1.4645, 65.7)),
    (INF, 1.9, (1.7219, 28.7)),  # 5
    (23.38, 15.56, None),
    (914, 3.04, (1.5325, 46.2)),  # 7: stop
    (53.13, 19.92, (1.6689, 48.8)),
    (-22.09, 2.37, (1.6043, 56.3)),
    (-227.7, 0.1, None),  # 10
    (272.8, 4.5, (1.6689, 48.8)),
    (INF, 42.5861, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2186621A/example-2")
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
