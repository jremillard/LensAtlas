"""US9405108B2/example-8: camera lens, 14 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 24.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.0359, 2.779, (1.63854, 55.38)),  # 1
    (-115.0091, 0.582, None),
    (29.1697, 0.884, (1.71299, 53.87)),
    (13.8954, 3.946, None),
    (-25.7555, 0.851, (1.80518, 25.42)),  # 5
    (26.7993, 6.95, None),
    (-17.9988, 0.897, (1.62299, 58.16)),
    (-98.3079, 2.461, (1.738, 32.26)),
    (-18.2535, 11.715, None),
    (44.0536, 2.374, (1.72047, 34.71)),  # 10
    (-44.0536, 0.643, None),
    (-37.9866, 0.788, (1.60342, 38.03)),
    (-101.6, 31.178, None),
    (40.6142, 1.795, (1.497, 81.54)),
    (-44.7319, 0.794, None),  # 15
    (INF, 1.986, None),  # 16: stop
    (-19.8048, 1.144, (1.51742, 52.43)),
    (16.9153, 0.589, None),
    (90.5883, 3.688, (1.53715, 74.81)),
    (-8.1797, 0.02, None),  # 20
    (-8.1196, 1.195, (1.788, 47.37)),
    (40.3923, 3.698, (1.53715, 74.81)),
    (-20.8848, 0.207, None),
    (96.4056, 4.111, (1.53715, 74.81)),
    (-15.2648, 0.475, None),  # 25
    (37.1467, 1.986, (1.497, 81.54)),
    (-71.0526, 7.159, None),
    (INF, 27.802, (1.51633, 64.14)),
    (INF, 1.192, (1.50847, 61.19)),
    (INF, 0.001564, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-8")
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
