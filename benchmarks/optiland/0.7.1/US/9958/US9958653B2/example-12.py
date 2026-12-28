"""US9958653B2/example-12: wide-angle lens, 14 elements, 12.22 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 12.22 / 1.28
HALF_FIELD = 46.215

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.722, 1.5, (1.48749, 70.23)),  # 1
    (17.855, 7.13, None),
    (36.016, 1.5, (1.497, 81.61)),
    (15.632, 4.52, None),
    (18.581, 1.5, (1.8061, 40.92)),  # 5
    (11.935, 1.94, None),
    (24.6, 7.59, (2.001, 29.13)),
    (-31.878, 2.38, (1.54814, 45.79)),
    (16.765, 8.06, None),
    (-26.687, 1.2, (1.85478, 24.8)),  # 10
    (23.196, 5.57, (1.72, 43.69)),
    (-32.692, 0.8, None),
    (INF, 0.4, None),  # 13: stop
    (53.958, 5.01, (1.91082, 35.25)),
    (-30.706, 0.55, None),  # 15
    (60.71, 5.8, (1.497, 81.61)),
    (-19.901, 1.2, (2.001, 29.13)),
    (-41.858, 2.42, None),
    (-234.486, 3.86, (1.84666, 23.78)),
    (-18.422, 1.01, (1.76182, 26.52)),  # 20
    (29.085, 6.88, None),
    (36.524, 6.22, (1.6935, 53.21)),
    (-19.09, 0.41, None),
    (-51.703, 2.0, (1.84666, 23.78)),
    (-133.252, 11.37, None),  # 25
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.59295e-05, -1.94871e-08, -6.46329e-11),
    6: (-0.634, -8.64751e-05, -1.30688e-07, 3.4252e-10),
    21: (0.0, 1.79113e-05, 3.98127e-08, -9.48115e-11),
    22: (0.0, -3.31913e-06, 3.95668e-08, -5.21567e-11),
    23: (0.0, 4.54848e-05, -2.78523e-08, 1.95054e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-12")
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
