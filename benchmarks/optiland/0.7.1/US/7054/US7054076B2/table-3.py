"""US7054076B2/table-3: camera lens, 6 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.172, 1.07, (1.788, 47.47)),  # 1
    (48.384, 0.161, None),
    (4.449, 1.423, (1.744, 44.72)),
    (INF, 0.718, (1.717, 29.51)),
    (2.87, 0.369, None),  # 5
    (INF, 0.435, None),  # 6: stop
    (-5.214, 0.694, (1.673, 32.21)),
    (7.935, 1.196, (1.744, 44.72)),
    (-7.935, 0.126, None),
    (15.546, 2.26, (1.713, 53.83)),  # 10
    (-15.546, 5.1212, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7054076B2/table-3")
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
