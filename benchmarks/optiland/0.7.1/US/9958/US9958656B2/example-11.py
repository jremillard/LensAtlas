"""US9958656B2/example-11: wide-angle lens, 15 elements, 7.14 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 7.14 / 2.89
HALF_FIELD = 56.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.633, 2.0, (1.816, 46.62)),  # 1
    (28.815, 7.1, None),
    (31.077, 2.0, (1.6935, 53.21)),
    (12.118, 11.4, None),
    (714.895, 1.2, (1.43875, 94.93)),  # 5
    (19.746, 5.0, None),
    (43.962, 3.5, (2.001, 29.13)),
    (430.433, 2.6, None),
    (130.145, 1.2, (1.43875, 94.93)),
    (24.661, 25.21, None),  # 10
    (36.864, 2.3, (1.804, 46.57)),
    (-107.817, 5.29, None),
    (-37.881, 0.92, (2.001, 29.13)),
    (-77.92, 3.91, None),
    (19.671, 1.7, (1.59201, 67.02)),  # 15
    (56.788, 1.5, None),
    (INF, 1.5, None),  # 17: stop
    (42.101, 2.3, (1.497, 81.54)),
    (-21.523, 0.7, None),
    (-21.051, 0.8, (1.7725, 49.6)),  # 20
    (-62.35, 1.5, None),
    (101.707, 0.8, (1.883, 40.76)),
    (15.742, 2.86, (1.43875, 94.93)),
    (-33.587, 0.7, None),
    (23.075, 1.78, (1.43875, 94.93)),  # 25
    (569.324, 1.49, None),
    (-16.29, 0.8, (1.64, 60.08)),
    (-186.188, 1.37, None),
    (55.335, 3.5, (1.59201, 67.02)),
    (-21.314, 15.05, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.11237e-05, 1.55779e-08, -1.38951e-11, 0.0),
    4: (-0.811, -2.87459e-05, -4.47774e-08, 0.0, 0.0),
    30: (0.0, 6.40511e-05, -2.20568e-07, 2.90093e-09, -1.37751e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-11")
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
