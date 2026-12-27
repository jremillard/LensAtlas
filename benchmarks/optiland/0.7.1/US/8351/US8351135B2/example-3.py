"""US8351135B2/example-3: camera lens, 4 elements, 2.551 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.551 / 2.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.076, 1.297, (1.8081, 46.6)),  # 1
    (-3.108, 1.279, None),
    (INF, 0.6, None),  # 3: stop
    (3.529, 1.595, (1.5362, 56)),
    (-0.706, 0.105, None),  # 5
    (-0.524, 0.56, (1.855, 23.8)),
    (-1.07, 0.081, None),
    (1.357, 0.702, (1.5362, 56)),
    (1.098, 0.896, None),
    (INF, 0.3, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

CONICS = {
    1: -0.5976389,
    2: -2.150732,
    4: 6.333006,
    5: -5.157875,
    6: -3.552472,
    7: -4.905066,
    8: -5.216663,
    9: -2.696644,
}  # by surface


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8351135B2/example-3")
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
