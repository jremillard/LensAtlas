"""US9638890B2/example-4: wide-angle lens, 11 elements, 4.094 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 4.094 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.83411, 2.741, (1.51633, 64.14)),  # 1
    (89.60864, 0.1, None),
    (17.62935, 1.75, (1.80518, 25.42)),
    (5.69786, 3.87, None),
    (-25.73877, 1.0, (1.63061, 59.97)),  # 5
    (6.89109, 1.997, None),
    (26.75278, 5.01, (1.73942, 29.55)),
    (5.3858, 4.5, (1.76904, 27.9)),
    (-16.08917, 0.1, None),
    (379.80485, 1.577, (1.66072, 32.91)),  # 10
    (-96.84457, 3.321, None),
    (INF, 2.237, None),  # 12: stop
    (-60.48376, 3.018, (1.48749, 70.24)),
    (-5.9521, 1.002, (1.84666, 23.78)),
    (-11.19595, 0.2, None),  # 15
    (21.24954, 2.409, (1.71299, 53.87)),
    (-24.76665, 0.1, None),
    (11.29793, 0.845, (1.90366, 31.31)),
    (6.23711, 3.572, (1.497, 81.54)),
    (INF, 5.0, None),  # 20
    (INF, 0.9, (1.51633, 64.14)),
    (INF, 2.422, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638890B2/example-4")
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
