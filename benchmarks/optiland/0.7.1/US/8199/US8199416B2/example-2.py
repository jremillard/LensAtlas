"""US8199416B2/example-2: camera lens, 4 elements, 2.37 mm, f/2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.37 / 2.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.237, 2.738, (1.8881, 40.8)),  # 1
    (-3.846, 1.785, None),
    (INF, 0.152, None),  # 3: stop
    (4.63, 1.644, (1.5182, 64.1)),
    (-1.283, 0.322, None),  # 5
    (-0.543, 0.35, (1.6197, 25.5)),
    (-1.08, 0.204, None),
    (1.705, 1.001, (1.5362, 56)),
    (6.681, 0.466, None),
    (INF, 0.98, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

CONICS = {
    1: -0.6209282,
    2: -1.1991034,
    4: 3.873214,
    5: -2.865558,
    6: -2.020369,
    7: -5.137743,
    8: -0.5203249,
    9: 5.405598,
}  # by surface


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8199416B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in CONICS:
        extra = {"conic": CONICS[i]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
