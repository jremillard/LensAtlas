"""US10191253B2/example-3: camera lens, 14 elements, 17.27 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 17.27 / 1.28
HALF_FIELD = 36.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.0, 1.5, (1.48749, 70.23)),  # 1
    (15.94, 6.68, None),
    (117.273, 1.2, (1.58313, 59.38)),
    (43.893, 5.24, (2.00069, 25.46)),
    (-32.953, 1.2, (1.58144, 40.75)),  # 5
    (17.981, 6.43, None),
    (-16.1, 1.2, (1.80518, 25.42)),
    (38.948, 6.76, (1.72916, 54.68)),
    (-25.538, 0.2, None),
    (-113.515, 2.27, (2.001, 29.13)),  # 10
    (-45.425, 0.2, None),
    (60.466, 5.42, (1.72916, 54.68)),
    (-43.382, 0.7, None),
    (INF, 0.4, None),  # 14: stop
    (31.583, 2.76, (1.497, 81.61)),  # 15
    (70.705, 3.77, None),
    (80.495, 1.2, (1.854, 40.39)),
    (21.402, 8.42, None),
    (59.511, 6.44, (1.43875, 94.93)),
    (-27.694, 0.2, None),  # 20
    (126.85, 3.39, (1.58313, 59.38)),
    (-46.638, 0.2, None),
    (56.417, 2.63, (1.43875, 94.93)),
    (-173.464, 2.57, None),
    (-52.866, 1.5, (1.84666, 23.78)),  # 25
    (-335.063, 11.34, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.42073e-05, 1.41551e-08, -4.10807e-11),
    17: (0.0, -2.78668e-05, 3.74803e-08, -5.39959e-11),
    18: (0.0, -2.14468e-05, 1.51713e-08, -9.12361e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-3")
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
