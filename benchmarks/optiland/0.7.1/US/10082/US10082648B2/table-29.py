"""US10082648B2/table-29: wide-angle lens, 6 elements, 6.26 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.259, 3.7, (1.80139, 45.5)),  # 1
    (2.71, 2.93, None),
    (-7.403, 2.822, (1.85135, 40.1)),
    (-6.754, -0.254, None),
    (INF, 3.474, None),  # 5: stop
    (20.346, 3.422, (1.55032, 75.5)),
    (-10.46, 0.1, None),
    (10.851, 3.357, (1.65844, 50.9)),
    (-10.851, 1.0, (1.84666, 23.8)),
    (14.583, 1.285, None),  # 10
    (7.063, 2.861, (1.55332, 71.7)),
    (-83.869, 3.658, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -3.79799e-04, -1.13353e-05, -8.89522e-07, 4.73436e-08, -7.30848e-10, 3.84216e-12),
    2: (-1.0, 8.03159e-05, -2.27561e-04, 3.04046e-05, -3.87017e-06, 3.30234e-07, -8.3475e-09),
    3: (-1.0, -1.65137e-03, -1.8298e-04, 2.24647e-05, -2.69113e-06, 8.72112e-08, 0.0),
    4: (-1.0, -8.54271e-04, -4.96999e-05, 6.34259e-06, -6.66119e-07, 2.46417e-08, 0.0),
    11: (0.0, -2.44234e-04, 1.78643e-06, -9.03745e-08, -8.31728e-10, 0.0, 0.0),
    12: (0.0, -1.55469e-04, 2.18036e-05, -6.95018e-07, 7.8493e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-29")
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
