"""US10107992B2/example-4: telephoto lens, 17 elements, 291 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 291 / 4.08
HALF_FIELD = 2.135

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.042, 10.54, (1.48749, 70.23)),  # 1
    (355.169, 45.98, None),
    (117.315, 3.2, (1.734, 51.47)),
    (50.625, 9.17, (1.43875, 94.93)),
    (436.317, 1.0, None),  # 5
    (62.921, 10.37, (1.43875, 94.93)),
    (-126.963, 3.06, (1.8061, 40.92)),
    (220.101, 23.97, None),
    (77.092, 2.61, (1.734, 51.47)),
    (39.084, 7.18, (1.54814, 45.79)),  # 10
    (-608.54, 3.53, None),
    (INF, 20.3, None),  # 12: stop
    (785.048, 2.1, (1.8081, 22.76)),
    (-97.884, 0.8, (1.713, 53.87)),
    (30.77, 23.99, None),  # 15
    (35.022, 5.52, (1.43875, 94.93)),
    (-88.54, 3.94, None),
    (272.276, 2.45, (1.92286, 20.88)),
    (-57.482, 0.9, (1.618, 63.4)),
    (22.993, 3.96, None),  # 20
    (-35.578, 0.9, (1.6968, 55.53)),
    (47.71, 3.28, None),
    (55.325, 8.11, (1.74951, 35.33)),
    (-23.482, 1.8, (1.92286, 20.88)),
    (-79.458, 0.3, None),  # 25
    (55.293, 8.49, (1.59551, 39.24)),
    (-27.707, 2.3, (1.92286, 20.88)),
    (-47.799, 29.45, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-4")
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
