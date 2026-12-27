"""US10830991B2/example-3: wide-angle lens, 14 elements, 12 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 12 / 1.43
HALF_FIELD = 45.175

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.532, 2.0, (1.48749, 70.23)),  # 1
    (16.489, 4.0, None),
    (31.116, 2.0, (1.497, 81.61)),
    (9.958, 12.94, None),
    (-17.003, 1.5, (1.497, 81.61)),  # 5
    (-76.992, 4.38, (1.84666, 23.78)),
    (-39.331, 3.17, None),
    (46.215, 6.2, (1.72916, 54.68)),
    (-21.146, 1.5, (1.69895, 30.13)),
    (31.663, 3.46, (1.43875, 94.93)),  # 10
    (1873.641, 0.4, None),
    (30.282, 5.04, (1.80518, 25.42)),
    (-190.27, 1.2, None),
    (INF, 1.2, None),  # 14: stop
    (40.175, 4.44, (1.43875, 94.93)),  # 15
    (-51.308, 0.4, None),
    (543.044, 4.77, (1.43875, 94.93)),
    (-18.15, 1.5, (1.64769, 33.79)),
    (72.975, 5.02, None),
    (-576.372, 2.0, (1.88202, 37.22)),  # 20
    (208.102, 0.4, None),
    (33.612, 7.78, (1.43875, 94.93)),
    (-15.137, 2.1, None),
    (-21.002, 2.0, (2.00069, 25.46)),
    (-24.744, 10.73, None),  # 25
    (INF, 4.0, (1.51633, 64.1)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.33231e-05, -1.04214e-07, 6.27652e-10, 0.0),
    4: (-0.241, 6.68858e-06, -2.99234e-07, 3.41965e-10, 0.0),
    20: (0.0, -5.87962e-05, -3.15433e-07, 5.54064e-10, 0.0),
    21: (0.0, 4.8127e-06, -1.79503e-07, 1.84575e-09, -1.22394e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830991B2/example-3")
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
