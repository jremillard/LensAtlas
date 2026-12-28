"""US8854747B2/example-1: camera lens, 7 elements, 21.78 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 21.78 / 2.05
HALF_FIELD = 32.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (-30.023, 0.7, (1.51742, 52.4)),  # 1
    (12.543, 0.93, None),
    (14.331, 3.26, (1.83481, 42.7)),
    (-61.934, 1.94, None),
    (INF, 3.14, None),  # 5: stop
    (19.402, 3.98, (1.883, 40.8)),
    (-10.941, 0.8, (1.78472, 25.7)),
    (19.741, 3.26, None),
    (-8.483, 0.8, (1.62588, 35.7)),
    (-247.157, 0.25, None),  # 10
    (59.414, 5.6, (1.883, 40.8)),
    (-15.716, 0.15, None),
    (-65.386, 2.32, (1.58313, 59.4)),
    (-26.414, 14.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.06417e-04, -2.68284e-07, -5.69512e-09, -5.83577e-14, -4.69051e-14),
    14: (0.0, 6.63637e-06, -1.81488e-07, -8.38345e-10, -2.73326e-12, 3.03992e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8854747B2/example-1")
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
