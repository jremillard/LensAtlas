"""US10976522B2/table-1: wide-angle lens, 6 elements, 9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.017, 6.352, (1.55332, 71.7)),  # 1
    (4.095, 2.443, None),
    (42.909, 2.404, (1.82115, 24.1)),
    (14.557, 3.942, None),
    (INF, 0.249, None),  # 5: stop
    (5.929, 1.933, (1.55332, 71.7)),
    (-7.857, 0.1, None),
    (21.132, 1.617, (1.55032, 75.5)),
    (-21.132, 0.7, (1.80809, 22.8)),
    (11.655, 0.198, None),  # 10
    (8.911, 2.561, (1.55332, 71.7)),
    (-7.592, 2.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, 1.936e-04, -6.81542e-05, 0.0, 5.13027e-06, 0.0, -1.478e-06, 0.0, 5.92027e-08, 0.0, -1.1238e-09, 0.0, 8.53266e-12, 0.0, 1.23881e-14, 0.0, -3.3893e-16),
    2: (-1.0, 6.09363e-04, -9.79823e-04, 0.0, -6.34016e-05, 0.0, -1.86492e-06, 0.0, 3.90749e-06, 0.0, -3.57191e-07, 0.0, 9.14e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 3.83492e-03, 0.0, -2.14977e-04, 0.0, 2.79634e-05, 0.0, -2.90421e-06, 0.0, 9.53234e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 4.39856e-03, 0.0, -3.47793e-04, 0.0, -2.93019e-05, 0.0, 4.19167e-06, 0.0, -1.1539e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.4532e-04, 0.0, 1.24536e-04, 0.0, -3.08837e-04, 0.0, 1.07146e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 2.79929e-03, 0.0, 3.5816e-04, 0.0, -2.00831e-04, 0.0, 2.68127e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 1.23207e-03, 0.0, 3.48541e-04, 0.0, -1.14214e-04, 0.0, 1.1331e-05, 0.0, -4.14528e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.44702e-02, 0.0, 3.25047e-03, 0.0, -3.76196e-04, 0.0, 2.23555e-05, 0.0, -5.47296e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
