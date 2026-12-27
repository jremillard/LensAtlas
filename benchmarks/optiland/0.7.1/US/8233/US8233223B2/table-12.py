"""US8233223B2/table-12: telephoto lens, 13 elements, 292 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 292 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (112.353, 20.16, (1.497, 81.6)),  # 1
    (-613.884, 0.5, None),
    (131.249, 11.12, (1.456, 90.3)),
    (423.03, 4.39, None),
    (-739.986, 4.6, (1.8061, 40.7)),  # 5
    (417.289, 31.45, None),
    (84.948, 3.6, (1.74265, 46.6)),
    (44.16, 15.93, (1.497, 81.6)),
    (198.702, 20.27, None),
    (227.202, 4.3, (1.80518, 25.5)),  # 10
    (-181.577, 2.3, (1.883, 40.8)),
    (74.365, 43.23, None),
    (INF, 8.0, None),  # 13: stop
    (118.788, 4.82, (1.84536, 26)),
    (-63.528, 2.5, (1.69915, 32.9)),  # 15
    (58.76, 6.45, None),
    (-92.71, 1.5, (1.4875, 70.4)),
    (87.412, 5.89, None),
    (125.439, 7.19, (1.83821, 37.9)),
    (-43.728, 1.7, (1.83916, 23.9)),  # 20
    (-209.425, 0.8, None),
    (66.167, 5.83, (1.497, 81.6)),
    (360.486, 4.0, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 72.51, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8233223B2/table-12")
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
