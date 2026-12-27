"""US8233223B2/table-8: telephoto lens, 13 elements, 292 mm, f/2.88. Optiland 0.7.1.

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
    (112.178, 20.69, (1.497, 81.6)),  # 1
    (-574.159, 0.5, None),
    (132.994, 11.27, (1.43384, 95.2)),
    (413.831, 4.62, None),
    (-632.93, 4.6, (1.8061, 40.7)),  # 5
    (471.546, 31.69, None),
    (84.14, 3.6, (1.74068, 46.7)),
    (44.135, 15.45, (1.497, 81.6)),
    (198.102, 20.48, None),
    (232.554, 4.3, (1.80518, 25.5)),  # 10
    (-182.639, 2.3, (1.883, 40.8)),
    (74.897, 42.17, None),
    (INF, 8.0, None),  # 13: stop
    (119.715, 4.84, (1.84541, 27)),
    (-63.058, 2.67, (1.69958, 34.2)),  # 15
    (59.449, 7.11, None),
    (-92.408, 1.5, (1.49, 70.1)),
    (87.06, 5.37, None),
    (130.295, 7.13, (1.83954, 37.9)),
    (-42.709, 1.7, (1.83498, 24)),  # 20
    (-197.835, 0.8, None),
    (63.883, 5.52, (1.497, 81.6)),
    (291.663, 4.11, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 72.61, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8233223B2/table-8")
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
