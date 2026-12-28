"""US8237842B2/example-6: wide-angle lens, 6 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10 / 2
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.29116, 5.21748, (1.788074, 46.571)),  # 1
    (15.65243, 14.89999, None),
    (78.71576, 4.3479, (1.508385, 64.14)),
    (12.92904, 6.86592, None),
    (36.3369, 16.81893, (1.817226, 23.778)),  # 5
    (-36.3369, 0.43479, None),
    (INF, 2.17395, None),  # 7: stop
    (INF, 4.3479, (1.817226, 23.778)),
    (13.60496, 13.41992, (1.684734, 55.535)),
    (-30.06466, 0.86958, None),  # 10
    (39.66773, 8.69579, (1.788074, 46.571)),
    (INF, 19.73552, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/example-6")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
