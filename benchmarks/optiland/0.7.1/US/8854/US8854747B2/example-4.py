"""US8854747B2/example-4: camera lens, 7 elements, 24 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 24 / 2
HALF_FIELD = 29.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-36.727, 0.7, (1.51742, 52.4)),  # 1
    (13.436, 0.75, None),
    (15.011, 3.47, (1.83481, 42.7)),
    (-94.93, 2.78, None),
    (INF, 2.82, None),  # 5: stop
    (19.386, 4.76, (1.883, 40.8)),
    (-11.085, 0.8, (1.80518, 25.4)),
    (21.32, 3.52, None),
    (-9.401, 0.8, (1.57501, 41.5)),
    (101.86, 0.25, None),  # 10
    (45.88, 5.45, (1.883, 40.8)),
    (-17.606, 1.53, None),
    (452.112, 3.57, (1.58313, 59.4)),
    (-60.013, 12.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.12157e-04, -8.38411e-07, -2.87693e-09, -5.11562e-11, 2.74733e-13),
    14: (0.0, -1.69977e-05, -6.43681e-07, -2.41312e-09, 2.73124e-11, -4.11866e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8854747B2/example-4")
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
