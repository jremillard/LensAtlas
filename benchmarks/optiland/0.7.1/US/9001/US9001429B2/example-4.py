"""US9001429B2/example-4: camera lens, 16 elements, 20 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 20 / 2.7
HALF_FIELD = 38.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (92.9313, 5.8, (1.80518, 25.42)),  # 1
    (58.5983, 11.0164, None),
    (78.0949, 17.5418, (1.62004, 36.26)),
    (658.6329, 0.686, None),
    (61.0537, 5.2, (1.7725, 49.6)),  # 5
    (34.3981, 9.7167, None),
    (88.5707, 4.2, (1.7725, 49.6)),
    (38.3585, 8.9521, None),
    (-458.1835, 4.0, (1.7725, 49.6)),
    (56.0705, 19.526, None),  # 10
    (213.8746, 16.8717, (1.62041, 60.29)),
    (-31.0021, 3.9, (1.53172, 48.84)),
    (51.924, 18.5109, None),
    (93.6387, 3.4, (1.80518, 25.42)),
    (40.5256, 17.9222, (1.801, 34.97)),  # 15
    (-91.0044, 10.9951, None),
    (47.8009, 3.6, (1.48749, 70.23)),
    (31.9554, 35.3672, None),
    (INF, 31.5855, None),  # 19: stop
    (62.0659, 16.5785, (1.43875, 94.93)),  # 20
    (-73.3, 7.2554, None),
    (100.7173, 3.2, (1.7432, 49.34)),
    (30.5171, 15.1428, (1.497, 81.54)),
    (-77.3912, 3.9024, None),
    (-43.0001, 2.9, (1.744, 44.78)),  # 25
    (37.0225, 13.0949, (1.497, 81.54)),
    (-77.4564, 0.3074, None),
    (55.641, 14.0337, (1.497, 81.54)),
    (-64.2454, 40.135764, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001429B2/example-4")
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
