"""US10107992B2/example-3: telephoto lens, 17 elements, 291.04 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 291.04 / 4.08
HALF_FIELD = 2.135

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.614, 10.6, (1.48749, 70.23)),  # 1
    (354.62, 44.96, None),
    (121.115, 3.2, (1.734, 51.47)),
    (51.291, 9.2, (1.43875, 94.93)),
    (492.362, 1.0, None),  # 5
    (63.414, 10.48, (1.43875, 94.93)),
    (-127.021, 3.06, (1.8061, 40.92)),
    (204.246, 23.99, None),
    (73.423, 2.67, (1.734, 51.47)),
    (38.139, 7.38, (1.54814, 45.79)),  # 10
    (-653.693, 4.07, None),
    (INF, 20.35, None),  # 12: stop
    (684.319, 2.1, (1.8081, 22.76)),
    (-99.61, 0.8, (1.713, 53.87)),
    (30.683, 24.09, None),  # 15
    (35.344, 5.38, (1.43875, 94.93)),
    (-90.808, 3.94, None),
    (181.821, 2.45, (1.92286, 18.9)),
    (-68.416, 0.9, (1.618, 63.4)),
    (21.925, 4.19, None),  # 20
    (-34.422, 0.9, (1.713, 53.87)),
    (54.789, 3.11, None),
    (57.947, 7.94, (1.74951, 35.33)),
    (-24.316, 1.8, (1.92286, 20.88)),
    (-82.795, 0.2, None),  # 25
    (60.0, 8.58, (1.65412, 39.68)),
    (-26.918, 2.3, (1.92286, 20.88)),
    (-50.468, 30.12, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-3")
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
