"""US11703666B2/table-1: wide-angle lens, 6 elements, 5.33 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.33 / 1.6
HALF_FIELD = 59.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.632, 1.0, (1.8478, 40.12)),  # 1
    (3.634, 2.662, None),
    (-14.9, 4.64, (1.7521, 25.05)),
    (-9.73, 0.15, None),
    (INF, 3.044, None),  # 5: stop
    (21.297, 3.22, (1.5925, 66.92)),
    (-7.662, 0.15, None),
    (40.75, 3.04, (1.603, 65.46)),
    (-8.4, 0.7, (1.7618, 26.61)),
    (15.53, 0.15, None),  # 10
    (12.05, 3.14, (1.618, 63.41)),
    (-36.5, 1.9, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 5.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.21882, -2.3791e-03, 1.0054e-04, -3.9881e-06, 7.4205e-08),
    2: (-1.0526, -5.8081e-04, 2.2769e-04, -1.3098e-05, 4.9203e-07),
    6: (0.0, -9.2597e-05, -8.172e-06, 5.5678e-07, -1.7474e-08),
    7: (0.0, 3.0574e-04, -5.8183e-06, 4.9641e-07, -1.3388e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/table-1")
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
