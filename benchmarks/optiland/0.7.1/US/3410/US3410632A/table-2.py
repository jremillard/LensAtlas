"""US3410632A/table-2: camera lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (209.46, 15.7, (1.62287, 60.06)),  # 1
    (INF, 0.35, None),
    (313.89, 6.28, (1.51871, 63.96)),
    (37.09, 40.47, None),
    (378.93, 17.44, (1.70586, 40.87)),  # 5
    (-209.46, 0.35, None),
    (54.12, 17.79, (1.70189, 38.38)),
    (52.69, 5.306, None),
    (INF, 4.114, None),  # 9: stop
    (-94.38, 2.79, (1.70442, 34.67)),  # 10
    (44.8, 12.21, (1.62287, 60.06)),
    (-63.29, 0.35, None),
    (-302.86, 6.98, (1.6966, 53.18)),
    (-80.32, 130.3529, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3410632A/table-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
