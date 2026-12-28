"""US10082648B2/table-49: wide-angle lens, 6 elements, 6.38 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.38 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.7, 3.2, (1.58313, 59.5)),  # 1
    (2.239, 2.709, None),
    (-6.726, 1.85, (1.8208, 42.7)),
    (-6.702, -0.304, None),
    (INF, 2.427, None),  # 5: stop
    (20.061, 3.286, (1.55032, 75.5)),
    (-8.185, 0.1, None),
    (9.794, 3.852, (1.65844, 50.9)),
    (-9.794, 0.7, (1.94595, 18)),
    (-855.909, 0.359, None),  # 10
    (13.728, 1.743, (1.55332, 71.7)),
    (61.506, 3.633, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-1.0, -2.75814e-04, -4.78259e-04, 0.0, -1.73307e-05, 0.0, -5.70212e-06, 0.0, 4.02511e-07, 0.0, -1.01861e-08, 0.0, 9.41926e-11),
    2: (-1.0, 0.0, -1.45649e-03, 0.0, 1.00529e-03, 0.0, -5.02109e-04, 0.0, 9.37772e-05, 0.0, -7.33965e-06, 0.0, 2.0337e-07),
    3: (-1.0, 0.0, -3.04409e-03, 0.0, 2.82701e-04, 0.0, -1.20934e-04, 0.0, 2.02118e-05, 0.0, -1.31318e-06, 0.0, 0.0),
    4: (-1.0, 0.0, -1.69283e-03, 0.0, 2.58587e-04, 0.0, -9.22176e-05, 0.0, 1.5089e-05, 0.0, -9.29631e-07, 0.0, 0.0),
    11: (0.0, 0.0, -1.15075e-03, 0.0, 1.08111e-04, 0.0, -5.85477e-06, 0.0, 1.12073e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -2.19775e-03, 0.0, 2.12333e-04, 0.0, -9.74758e-06, 0.0, 1.73312e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-49")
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
