"""US9405108B2/example-9: camera lens, 14 elements, 10 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 10 / 2.3
HALF_FIELD = 23.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.6537, 2.354, (1.51742, 52.43)),  # 1
    (409.7181, 0.073, None),
    (24.3742, 0.837, (1.618, 63.33)),
    (11.4347, 2.343, None),
    (51.1421, 0.691, (1.72342, 37.95)),  # 5
    (21.8063, 2.201, None),
    (-27.5096, 1.105, (1.80518, 25.42)),
    (44.0155, 7.873, None),
    (-52.9373, 1.623, (1.80518, 25.42)),
    (-21.6979, 19.566, None),  # 10
    (36.1926, 1.473, (1.60562, 43.7)),
    (-91.009, 12.119, None),
    (INF, 11.799, None),  # 13: stop
    (214.2251, 2.501, (1.58913, 61.14)),
    (-13.981, 1.105, (1.834, 37.16)),  # 15
    (-22.2201, 0.732, None),
    (21.9256, 0.978, (1.48749, 70.23)),
    (34.1474, 0.471, (1.58144, 40.75)),
    (12.0969, 1.901, None),
    (-9.349, 0.839, (1.804, 46.58)),  # 20
    (20.7715, 3.334, (1.497, 81.54)),
    (-14.3296, 0.0, None),
    (56.3479, 4.692, (1.497, 81.54)),
    (-13.0569, 0.438, None),
    (22.7265, 2.145, (1.497, 81.54)),  # 25
    (-106.1534, 6.623, None),
    (INF, 25.779, (1.51633, 64.14)),
    (INF, 1.105, (1.50847, 61.19)),
    (INF, 0.002199, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-9")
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
