"""US12498553B2/table-5: microscope tube lens, 4 elements, 200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.043, 5.1, (1.6228, 57.03)),  # 1: stop
    (-75.043, 2.0, (1.7495, 35.19)),
    (1600.58, 7.5, None),
    (50.256, 5.1, (1.66755, 41.96)),
    (-84.541, 1.8, (1.61266, 44.4)),  # 5
    (36.911, 168.438, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498553B2/table-5")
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
