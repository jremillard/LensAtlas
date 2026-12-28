"""US9405108B2/example-6: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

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
HALF_FIELD = 28.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0884, 3.237, (1.70154, 41.24)),  # 1
    (384.8019, 0.097, None),
    (35.9455, 1.015, (1.63854, 55.38)),
    (17.3466, 3.76, None),
    (108.3901, 0.894, (1.62041, 60.29)),  # 5
    (21.7691, 4.354, None),
    (-31.7646, 0.774, (1.58913, 61.14)),
    (60.9474, 10.981, None),
    (-96.9782, 0.827, (1.84661, 23.78)),
    (24.732, 5.402, (1.738, 32.26)),  # 10
    (-36.3082, 15.359, None),
    (34.6544, 2.666, (1.7495, 35.28)),
    (-217.1542, 7.002, None),
    (25.6579, 0.725, (1.48749, 70.23)),
    (15.0992, 21.494, None),  # 15
    (INF, 7.614, None),  # 16: stop
    (111.3602, 3.449, (1.497, 81.54)),
    (-24.7471, 0.972, None),
    (-21.5612, 0.532, (1.72916, 54.68)),
    (27.6715, 0.429, None),  # 20
    (63.9589, 3.097, (1.48749, 70.23)),
    (-13.5757, 0.29, None),
    (-11.9088, 0.633, (1.788, 47.37)),
    (50.0219, 3.319, (1.53715, 74.81)),
    (-19.6002, 0.484, None),  # 25
    (121.8129, 4.03, (1.53715, 74.81)),
    (-17.3652, 0.25, None),
    (39.9649, 2.651, (1.497, 81.54)),
    (-64.6217, 8.716, None),
    (INF, 33.841, (1.51633, 64.14)),  # 30
    (INF, 1.45, (1.50847, 61.19)),
    (INF, 0.00415, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-6")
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
