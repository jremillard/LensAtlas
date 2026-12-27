"""US8873162B2/table-4: camera lens, 13 elements, 167.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 167.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (193.452, 8.8, (1.48915, 70.2)),  # 1: stop
    (-461.963, 0.3, None),
    (133.33, 13.8, (1.49845, 81.1)),
    (-203.627, 1.3, None),
    (-199.963, 4.3, (1.61669, 44)),  # 5
    (199.963, 89.054, None),
    (172.546, 8.4, (1.62409, 33.5)),
    (-60.561, 2.4, (1.61669, 44)),
    (76.744, 35.773, None),
    (8008.43, 2.3, (1.48915, 70.2)),  # 10
    (97.756, 5.0, None),
    (-107.668, 2.0, (1.73234, 54.4)),
    (68.366, 5.0, (1.81264, 25.2)),
    (346.508, 101.408, None),
    (116.707, 5.0, (1.59143, 60.6)),  # 15
    (-150.657, 6.0, None),
    (-45.364, 3.5, (1.76167, 27.3)),
    (-59.427, 0.5, None),
    (65.995, 5.0, (1.62033, 63)),
    (-202.293, 0.5, None),  # 20
    (54.889, 5.5, (1.62033, 63)),
    (-223.543, 2.0, (1.61669, 44)),
    (31.631, 9.961, None),
    (INF, 107.254, (1.57125, 55.7)),
    (INF, 31.994, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873162B2/table-4")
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
