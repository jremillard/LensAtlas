"""US10139588B2/example-5: camera lens, 9 elements, 15.868 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 15.868 / 1.82
HALF_FIELD = 20.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.43557, 3.7, (1.64705, 33.79)),  # 1
    (9.66138, 2.515, None),
    (INF, 1.4, (1.59812, 61.22)),
    (20.82978, 4.059, None),
    (28.61058, 4.5, (1.93978, 34.03)),  # 5
    (-11.63886, 1.919, (1.73858, 28.07)),
    (-4336.58091, 10.0, None),
    (INF, 0.65, None),  # 8: stop
    (12.47873, 4.4, (1.88911, 39.1)),
    (78.8648, 0.361, None),  # 10
    (INF, 1.6, (1.62994, 35.02)),
    (9.00448, 1.775, None),
    (29.67057, 5.26, (1.56878, 62.3)),
    (-8.196, 2.0, (1.92384, 18.81)),
    (-18.05102, 2.0, None),  # 15
    (72.09957, 2.8, (2.00001, 26.98)),
    (-72.09957, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 6.515, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139588B2/example-5")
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
