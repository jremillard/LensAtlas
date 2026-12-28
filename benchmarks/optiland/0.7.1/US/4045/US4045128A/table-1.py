"""US4045128A/table-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.8306, 3.625, (1.48749, 70.1)),  # 1
    (-32.7526, 2.234, None),
    (-28.0632, 1.25, (1.8061, 40.9)),
    (-258.3399, 0.125, None),
    (40.9645, 3.25, (1.48749, 70.1)),  # 5
    (-55.6211, 18.11, None),
    (INF, 6.895, None),  # 7: stop
    (8.5369, 1.25, (1.58913, 61.1)),
    (7.6866, 2.25, None),
    (36.3034, 0.75, (1.7552, 27.5)),  # 10
    (108.9485, 0.625, (1.713, 53.9)),
    (19.0641, 39.6446, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4045128A/table-1")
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
