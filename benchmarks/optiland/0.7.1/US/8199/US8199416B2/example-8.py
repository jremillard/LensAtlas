"""US8199416B2/example-8: camera lens, 4 elements, 2.642 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.642 / 2.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.3529, 2.4175, (1.5362, 56)),  # 1
    (-3.0059, 1.2222, None),
    (INF, 0.175, None),  # 3: stop
    (-152.2296, 1.2597, (1.59143, 61.2)),
    (-1.2822, 0.4067, None),  # 5
    (-0.6707, 0.35, (1.63813, 23.2)),
    (-1.147, 0.5266, None),
    (1.6644, 0.7541, (1.5362, 56)),
    (2.1532, 0.7592, None),
    (INF, 0.5, (1.51825, 64.1)),  # 10
    (INF, 0.4, None),
]

CONICS = {
    1: 0.26286288,
    2: -6.1881161,
    4: -76177227000000.0,
    5: -2.2060153,
    6: -1.1826928,
    7: -0.2643017,
    8: 0.43097689,
    9: -3.2329182,
}  # by surface


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8199416B2/example-8")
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
