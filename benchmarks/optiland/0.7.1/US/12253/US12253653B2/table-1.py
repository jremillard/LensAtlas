"""US12253653B2/table-1: wide-angle lens, 4 elements, 1.99 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.99 / 2.2
HALF_FIELD = 48.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.676, None),  # 1: stop
    (2.628, 0.478, (1.67, 19.39)),
    (1.752, 0.196, None),
    (5.303, 1.458, (1.5444, 55.82)),
    (2.277, 0.023, None),  # 5
    (1.144, 1.092, (1.5444, 55.82)),
    (-0.845, 0.13, None),
    (5.064, 0.573, (1.67, 19.39)),
    (0.85, 0.443, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-32.95, 3.6906e-01, 4.5495e-01, -6.3045e+00, 3.1072e+01, -8.6933e+01, 1.4858e+02, -1.53e+02, 8.7366e+01, -2.132e+01),
    3: (-24.753, 1.1901e+00, -3.5429e+00, 5.5772e+01, -6.9578e+02, 5.5816e+03, -2.7385e+04, 8.0307e+04, -1.2816e+05, 8.4623e+04),
    4: (35.607, 3.4399e-01, -5.9408e+00, 1.4171e+02, -2.0958e+03, 1.932e+04, -1.1063e+05, 3.8129e+05, -7.2113e+05, 5.7151e+05),
    5: (-39.553, 3.1155e-01, -4.9562e+00, 1.7092e+01, -3.7239e+01, 5.4702e+01, -5.3684e+01, 3.3829e+01, -1.2447e+01, 2.0509e+00),
    6: (-3.4565, 3.1521e-01, -3.016e+00, 9.6873e+00, -1.9405e+01, 2.5188e+01, -2.1122e+01, 1.104e+01, -3.2665e+00, 4.169e-01),
    7: (-3.6373, 4.6602e-01, -1.5687e+00, 3.5642e+00, -6.1203e+00, 6.9834e+00, -5.0566e+00, 2.2338e+00, -5.4892e-01, 5.753e-02),
    8: (3.9678, 8.5666e-02, -1.2274e+00, 1.9859e+00, -2.4342e+00, 2.3379e+00, -1.5072e+00, 5.8754e-01, -1.2389e-01, 1.0805e-02),
    9: (-5.3775, -9.6837e-02, -2.2544e-01, 4.1781e-01, -3.6318e-01, 1.8959e-01, -6.1798e-02, 1.2318e-02, -1.3763e-03, 6.6193e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12253653B2/table-1")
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
