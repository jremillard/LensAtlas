"""US10191253B2/example-2: camera lens, 12 elements, 17.27 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 17.27 / 1.29
HALF_FIELD = 36.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.0, 1.5, (1.51633, 64.14)),  # 1
    (15.321, 7.79, None),
    (51.957, 4.18, (2.00069, 25.46)),
    (-40.711, 1.67, (1.58144, 40.75)),
    (18.522, 6.11, None),  # 5
    (-15.466, 2.14, (1.80518, 25.42)),
    (40.917, 5.53, (1.72916, 54.68)),
    (-29.285, 0.4, None),
    (477.426, 3.4, (2.001, 29.13)),
    (-41.268, 0.4, None),  # 10
    (76.38, 3.61, (1.72916, 54.68)),
    (-64.022, 0.6, None),
    (INF, 0.6, None),  # 13: stop
    (25.427, 2.74, (1.43875, 94.93)),
    (49.067, 4.29, None),  # 15
    (100.636, 1.2, (1.88202, 37.22)),
    (20.772, 7.85, None),
    (52.118, 6.63, (1.43875, 94.93)),
    (-25.082, 0.4, None),
    (35.5, 5.63, (1.43875, 94.93)),  # 20
    (-35.582, 4.29, None),
    (-25.262, 1.5, (1.84666, 23.78)),
    (-38.219, 11.33, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -6.25493e-06, 3.64926e-09, 2.64667e-11),
    2: (-0.044, -3.93649e-06, -2.5751e-08, -7.47822e-11),
    16: (0.0, -3.64663e-05, 7.1628e-08, -1.39163e-10),
    17: (0.0, -2.996e-05, 3.10159e-08, -1.2213e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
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
