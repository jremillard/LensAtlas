"""US11150466B2/example-3: telephoto lens, 17 elements, 588 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 588 / 4
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (173.681, 16.88, (1.618, 63.4)),  # 1
    (923.66, 93.24, None),
    (119.951, 18.07, (1.437, 95.1)),
    (-336.93, 2.0, (1.72, 43.69)),
    (107.34, 1.87, None),  # 5
    (72.603, 17.12, (1.437, 95.1)),
    (750.579, 13.88, None),
    (183.029, 4.2, (1.713, 53.87)),
    (60.039, 11.9, (1.437, 95.1)),
    (139.315, 57.16, None),  # 10
    (-55.827, 3.2, (1.7725, 49.6)),
    (-646.205, 4.55, (1.89286, 20.36)),
    (-117.279, 7.47, None),
    (INF, 42.28, None),  # 14: stop
    (80.702, 3.0, (1.72, 43.69)),  # 15
    (50.803, 10.01, (1.497, 81.54)),
    (-161.109, 8.71, None),
    (57.865, 6.8, (1.883, 40.76)),
    (-277.315, 3.0, (1.59522, 67.74)),
    (39.167, 5.46, None),  # 20
    (-130.158, 2.5, (1.83481, 42.73)),
    (106.719, 35.33, None),
    (208.59, 7.64, (1.60342, 38.03)),
    (-51.727, 2.5, (1.89286, 20.36)),
    (-80.577, 40.07, None),  # 25
    (-56.729, 2.5, (1.83481, 42.73)),
    (-389.119, 9.98, None),
    (122.996, 7.29, (1.51742, 52.43)),
    (-103.071, 41.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150466B2/example-3")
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
