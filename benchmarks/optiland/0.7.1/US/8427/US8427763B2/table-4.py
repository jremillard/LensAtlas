"""US8427763B2/table-4: camera lens, 9 elements, 32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.0, 3.53, (1.5924, 68.36)),  # 1
    (234.8452, 0.1, None),
    (24.4487, 3.93, (1.5924, 68.36)),
    (79.8238, 0.1, None),
    (19.5757, 5.63, (1.816, 46.62)),  # 5
    (19.2626, 1.57, None),
    (48.1037, 0.8, (1.6727, 32.1)),
    (10.9088, 4.05, None),
    (INF, 4.23, None),  # 9: stop
    (-12.2741, 0.8, (1.6989, 30.13)),  # 10
    (59.2157, 5.08, (1.883, 40.76)),
    (-19.1818, 0.1, None),
    (-122.251, 2.09, (1.755, 52.32)),
    (-42.578, 0.1, None),
    (38.5205, 4.67, (1.883, 40.76)),  # 15
    (-25.0706, 4.03, (1.7618, 26.52)),
    (-223.277, 7.59, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-4")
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
