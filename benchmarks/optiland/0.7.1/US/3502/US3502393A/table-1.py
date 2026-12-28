"""US3502393A/table-1: camera lens, 6 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.547, 3.5, (1.51633, 64.1)),  # 1
    (-400.409, 1.5, None),
    (-78.028, 1.0, (1.76182, 26.5)),
    (219.828, 1.5, None),
    (28.091, 3.2, (1.51276, 59.76)),  # 5
    (174.583, 20.0, None),
    (203.294, 2.0, (1.53256, 46)),
    (-80.194, 10.0, None),
    (INF, 0.5, None),  # 9: stop
    (-16.25, 1.2, (1.5927, 35.8)),  # 10
    (-9.85, 0.8, (1.67, 57.3)),
    (-146.469, 28.9661, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3502393A/table-1")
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
