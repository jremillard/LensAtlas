"""US8199416B2/example-6: camera lens, 4 elements, 2.641 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.641 / 2.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.439, 0.84, (1.8881, 40.8)),  # 1
    (-2.526, 1.087, None),
    (INF, 0.035, None),  # 3: stop
    (4.431, 1.713, (1.5661, 60.7)),
    (-1.34, 0.32, None),  # 5
    (-0.52, 0.388, (1.855, 23.8)),
    (-1.022, 0.091, None),
    (1.629, 1.068, (1.6998, 55.5)),
    (5.027, 0.471, None),
    (INF, 0.98, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

CONICS = {
    1: -1.0900547,
    2: -2.216693,
    4: -3.119,
    5: -2.782157,
    6: -1.9651467,
    7: -3.682487,
    8: -0.545459,
    9: 1.896911,
}  # by surface


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8199416B2/example-6")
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
