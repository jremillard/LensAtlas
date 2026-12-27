"""US10830991B2/example-2: camera lens, 14 elements, 12.33 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.33 / 1.43
HALF_FIELD = 44.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.359, 1.5, (1.48749, 70.23)),  # 1
    (17.447, 4.0, None),
    (28.0, 1.05, (1.497, 81.61)),
    (10.998, 12.21, None),
    (-23.269, 2.78, (1.804, 46.57)),  # 5
    (-263.331, 7.0, (1.84666, 23.78)),
    (-48.151, 2.94, None),
    (34.802, 4.7, (1.6968, 55.53)),
    (-69.074, 4.34, None),
    (-29.726, 1.0, (1.69895, 30.13)),  # 10
    (24.142, 5.42, (1.43875, 94.93)),
    (-69.211, 0.4, None),
    (43.592, 5.43, (1.80518, 25.42)),
    (-66.668, 1.2, None),
    (INF, 1.2, None),  # 15: stop
    (23.844, 6.23, (1.497, 81.61)),
    (-40.207, 0.4, None),
    (128.972, 3.47, (1.43875, 94.93)),
    (-28.86, 1.5, (1.64769, 33.79)),
    (22.338, 6.68, None),  # 20
    (-25.599, 1.5, (1.88202, 37.22)),
    (-35.024, 0.74, None),
    (40.421, 6.59, (1.43875, 94.93)),
    (-15.529, 2.1, None),
    (-22.517, 2.0, (2.00069, 25.46)),  # 25
    (-25.897, 10.75, None),
    (INF, 4.0, (1.51633, 64.1)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.97524e-05, -6.94238e-08, 3.0228e-10),
    4: (-0.346, 2.695e-06, -1.37276e-07, -9.7137e-11),
    16: (0.0, -4.2354e-06, -1.84329e-09, -1.18407e-10),
    17: (0.0, 1.83935e-05, -6.52797e-08, 1.06552e-10),
    22: (0.0, 4.6877e-05, 1.64627e-07, 6.00709e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830991B2/example-2")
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
