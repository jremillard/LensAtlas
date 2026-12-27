"""US7312935B2/example-11: camera lens, 7 elements, 50 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 50 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.65, 3.11, (1.885, 41)),  # 1
    (49.625, 1.42, None),
    (16.286, 3.91, (1.5982, 61.5)),
    (66.101, 1.8, (1.6091, 35.8)),
    (10.547, 4.22, None),  # 5
    (INF, 3.88, None),  # 6: stop
    (-64.934, 4.0, (1.885, 41)),
    (-23.648, 0.76, None),
    (-14.556, 0.88, (1.5532, 39.8)),
    (-10.69, 2.09, (1.8672, 29.5)),  # 10
    (-59.251, 5.0, (1.885, 41)),
    (-16.017, 37.484455, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-11")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
