"""US9405108B2/example-5: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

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
    (47.0437, 3.35, (1.67003, 47.23)),  # 1
    (330.2142, 0.097, None),
    (34.7902, 1.015, (1.62299, 58.16)),
    (16.7348, 3.911, None),
    (117.0256, 0.89, (1.62041, 60.29)),  # 5
    (22.4972, 4.23, None),
    (-32.0741, 0.774, (1.62299, 58.16)),
    (60.4108, 11.67, None),
    (-119.2924, 0.779, (1.84661, 23.78)),
    (24.8416, 5.371, (1.738, 32.26)),  # 10
    (-37.261, 15.386, None),
    (34.9176, 2.678, (1.7495, 35.28)),
    (-188.1975, 6.73, None),
    (25.4222, 0.725, (1.48749, 70.23)),
    (14.8481, 21.43, None),  # 15
    (INF, 7.735, None),  # 16: stop
    (113.1459, 2.379, (1.497, 81.54)),
    (-24.3331, 0.941, None),
    (-21.3273, 0.532, (1.7432, 49.34)),
    (26.4153, 0.45, None),  # 20
    (65.3902, 3.128, (1.51633, 64.14)),
    (-13.4188, 0.28, None),
    (-11.7678, 0.633, (1.7725, 49.6)),
    (71.536, 3.486, (1.497, 81.54)),
    (-18.6012, 0.793, None),  # 25
    (124.6524, 4.046, (1.497, 81.54)),
    (-17.0531, 0.244, None),
    (39.7147, 2.683, (1.497, 81.54)),
    (-63.1218, 8.717, None),
    (INF, 33.841, (1.51633, 64.14)),  # 30
    (INF, 1.45, (1.50847, 61.19)),
    (INF, 0.002766, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-5")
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
