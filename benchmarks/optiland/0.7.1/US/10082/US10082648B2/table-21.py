"""US10082648B2/table-21: wide-angle lens, 6 elements, 6.26 mm, f/1.6. Optiland 0.7.1.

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
    (5.661, 3.869, (1.58313, 59.5)),  # 1
    (2.445, 3.918, None),
    (-8.553, 2.5, (1.88202, 37.2)),
    (-7.324, 0.34, None),
    (INF, 3.569, None),  # 5: stop
    (25.08, 4.1, (1.55032, 75.5)),
    (-10.986, 0.138, None),
    (15.231, 1.0, (1.92286, 20.9)),
    (6.525, 3.734, (1.7725, 49.6)),
    (28.103, 0.1, None),  # 10
    (8.654, 3.665, (1.55032, 75.5)),
    (123.416, 1.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 2.434, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-1.0, 0.0, -3.47741e-04, 0.0, -1.38749e-05, 0.0, -1.44077e-06, 0.0, 7.07668e-08, 0.0, -1.15489e-09, 0.0, 6.76641e-12),
    2: (-1.0, 0.0, 2.34139e-04, 0.0, -1.57714e-04, 0.0, -1.79401e-05, 0.0, 2.77809e-06, 0.0, -1.31636e-07, 0.0, 2.61888e-09),
    3: (-1.0, 9.86161e-05, -8.50683e-04, 0.0, -1.57785e-04, 0.0, 2.1792e-05, 0.0, -2.65296e-06, 0.0, 1.86141e-07, 0.0, -5.8514e-09),
    4: (-1.0, 2.60017e-04, -6.84008e-04, 0.0, -8.48713e-06, 0.0, -2.46909e-08, 0.0, -8.37064e-08, 0.0, 1.25123e-08, 0.0, -5.52069e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-21")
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
