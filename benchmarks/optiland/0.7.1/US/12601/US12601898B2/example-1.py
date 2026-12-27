"""US12601898B2/example-1: telephoto lens, 14 elements, 145.65 mm, f/8.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.65 / 8.26
HALF_FIELD = 10.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.8153, 1.5078, (1.91082, 35.25)),  # 1
    (125.3214, 0.1001, None),
    (20.1525, 3.7877, (1.497, 81.54)),
    (162.8269, 1.2378, None),
    (-54.5472, 1.5003, (1.6968, 56.2)),  # 5
    (68.0984, 2.4123, (1.53172, 48.85)),
    (-43.3719, 0.1002, None),
    (40.6255, 1.5002, (1.91082, 35.25)),
    (13.3958, 3.2905, (1.497, 81.54)),
    (133.826, 1.5005, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (31.9091, 5.008, (1.6172, 53.93)),
    (-153.7992, 0.9999, (1.6595, 57.38)),
    (20.5896, 10.1295, None),
    (-93.2866, 2.0094, (1.85026, 32.3)),  # 15
    (-11.1108, 1.5099, (1.816, 46.55)),
    (26.5955, 1.6893, None),
    (24.7869, 3.823, (1.57501, 41.51)),
    (-16.246, 1.5, (1.6968, 56.2)),
    (53.7465, 7.0453, None),  # 20
    (49.211, 4.8109, (1.6398, 34.47)),
    (-45.0978, 3.9381, None),
    (-28.7098, 1.4003, (1.94595, 17.98)),
    (-60.3284, 33.9881, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 0.09492, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-1")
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
