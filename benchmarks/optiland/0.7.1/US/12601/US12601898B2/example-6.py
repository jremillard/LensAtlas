"""US12601898B2/example-6: telephoto lens, 13 elements, 145.68 mm, f/8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.68 / 8.25
HALF_FIELD = 10.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.6674, 1.512, (1.91082, 35.25)),  # 1
    (125.3378, 0.1004, None),
    (19.9202, 3.7965, (1.497, 81.54)),
    (149.677, 1.198, None),
    (-53.9042, 1.5005, (1.713, 53.83)),  # 5
    (69.3397, 2.5628, (1.53172, 48.85)),
    (-41.9773, 0.1005, None),
    (40.1036, 1.5005, (1.91082, 35.25)),
    (13.5963, 3.2522, (1.497, 81.54)),
    (139.0641, 1.5, None),  # 10
    (INF, 2.1894, None),  # 11: stop
    (32.4925, 4.7497, (1.61309, 60.61)),
    (20.5761, 9.2795, None),
    (-87.976, 2.2027, (1.8061, 33.27)),
    (-10.0417, 1.5003, (1.816, 46.55)),  # 15
    (29.5183, 1.8977, None),
    (25.3837, 3.8321, (1.59551, 39.23)),
    (-16.6772, 1.5001, (1.6968, 56.2)),
    (44.0247, 7.565, None),
    (48.0163, 5.0804, (1.64769, 33.84)),  # 20
    (-43.8702, 3.9767, None),
    (-29.9832, 1.4005, (1.94595, 17.98)),
    (-73.7262, 34.1033, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.098924, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-6")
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
