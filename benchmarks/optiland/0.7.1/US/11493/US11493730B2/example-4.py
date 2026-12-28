"""US11493730B2/example-4: camera lens, 15 elements, 24 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24 / 1.8
HALF_FIELD = 42.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.958, 1.5, (1.883, 40.8)),  # 1
    (22.723, 5.76, None),
    (52.959, 1.5, (1.497, 81.5)),
    (19.543, 14.68, None),
    (48.716, 4.57, (2.0033, 28.3)),  # 5
    (-69.781, 0.1, None),
    (-146.982, 1.5, (1.58913, 61.1)),
    (46.911, 7.11, None),
    (-29.095, 1.5, (1.7552, 27.5)),
    (32.057, 6.86, (1.883, 40.8)),  # 10
    (-29.489, 0.57, None),
    (58.814, 1.5, (1.834, 37.2)),
    (18.364, 5.5, (1.51633, 64.1)),
    (-450.458, 0.5, None),
    (INF, 9.72, None),  # 15: stop
    (33.339, 1.8, (1.755, 52.3)),
    (54.878, 0.1, None),
    (29.277, 7.18, (1.497, 81.5)),
    (-241.601, 0.5, None),
    (67.831, 1.5, (1.90525, 35)),  # 20
    (21.669, 4.99, None),
    (34.537, 6.51, (1.8, 29.8)),
    (-40.87, 0.15, None),
    (-77.991, 1.5, (1.8081, 22.8)),
    (52.95, 0.42, None),  # 25
    (64.506, 2.14, (1.43875, 94.7)),
    (299.876, 3.79, None),
    (-69.528, 1.5, (1.854, 40.4)),
    (-231.103, 15.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 6.49747e-06, 1.22446e-08, 6.29862e-11),
    28: (0.0, -2.21865e-05, -3.07822e-08, -1.01299e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493730B2/example-4")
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
