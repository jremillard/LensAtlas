"""US11150466B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392 / 2.88
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (165.519, 16.15, (1.618, 63.4)),  # 1
    (1237.782, 99.07, None),
    (91.53, 18.28, (1.437, 95.1)),
    (-205.819, 2.0, (1.6134, 44.27)),
    (62.066, 1.93, None),  # 5
    (57.229, 11.51, (1.437, 95.1)),
    (150.871, 26.68, None),
    (69.632, 4.2, (1.79952, 42.22)),
    (36.781, 11.9, (1.437, 95.1)),
    (122.301, 38.11, None),  # 10
    (-280.484, 2.4, (1.72916, 54.68)),
    (56.242, 4.3, (1.89286, 20.36)),
    (120.046, 5.0, None),
    (INF, 28.83, None),  # 14: stop
    (58.292, 2.4, (1.72, 43.69)),  # 15
    (38.857, 8.11, (1.53775, 74.7)),
    (-154.955, 4.91, None),
    (62.73, 5.16, (1.883, 40.76)),
    (-232.969, 1.8, (1.59522, 67.74)),
    (32.442, 5.37, None),  # 20
    (-96.657, 1.8, (1.53775, 74.7)),
    (70.777, 6.93, None),
    (87.618, 10.28, (1.78472, 25.68)),
    (-29.266, 2.2, (1.89286, 20.36)),
    (-62.544, 10.4, None),  # 25
    (-48.695, 2.2, (1.89286, 20.36)),
    (111.184, 6.65, None),
    (58.701, 8.79, (1.58144, 40.75)),
    (-117.297, 32.79, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150466B2/example-1")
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
