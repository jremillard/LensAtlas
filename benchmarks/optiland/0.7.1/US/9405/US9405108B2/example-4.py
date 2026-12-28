"""US9405108B2/example-4: camera lens, 16 elements, 10 mm, f/2.5. Optiland 0.7.1.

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
HALF_FIELD = 31.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.6244, 4.17, (1.62299, 58.16)),  # 1
    (342.8017, 0.107, None),
    (38.4051, 1.147, (1.618, 63.33)),
    (17.8824, 4.848, None),
    (82.6651, 0.965, (1.71299, 53.87)),  # 5
    (22.3424, 6.268, None),
    (-25.5241, 0.857, (1.618, 63.33)),
    (195.3033, 6.954, None),
    (-57.4995, 0.97, (1.84661, 23.78)),
    (36.2694, 6.107, (1.7495, 35.33)),  # 10
    (-28.6044, 15.673, None),
    (36.6738, 2.742, (1.71736, 29.52)),
    (-286.0788, 1.765, None),
    (34.3412, 0.804, (1.497, 81.54)),
    (18.7183, 34.389, None),  # 15
    (INF, 8.975, None),  # 16: stop
    (139.0259, 2.143, (1.497, 81.54)),
    (-29.3123, 0.931, None),
    (-27.4161, 0.536, (1.788, 47.37)),
    (27.6022, 0.493, None),  # 20
    (61.9035, 2.88, (1.51742, 52.43)),
    (-16.0045, 0.454, None),
    (-12.994, 0.648, (1.788, 47.37)),
    (27.7002, 3.574, (1.618, 63.33)),
    (-25.4591, 0.0, None),  # 25
    (65.3022, 3.855, (1.618, 63.33)),
    (-21.3736, 0.269, None),
    (46.6856, 0.755, (1.71299, 53.87)),
    (21.6274, 4.635, (1.497, 81.54)),
    (-37.7068, 9.646, None),  # 30
    (INF, 37.509, (1.51633, 64.14)),
    (INF, 1.608, (1.50847, 61.19)),
    (INF, 0.004183, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-4")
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
