"""US10082648B2/table-13: wide-angle lens, 7 elements, 6.26 mm, f/1.6. Optiland 0.7.1.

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
    (7.838, 4.07, (1.58313, 59.5)),  # 1
    (2.767, 3.553, None),
    (-9.748, 2.36, (1.8208, 42.7)),
    (-7.041, 0.452, None),
    (INF, 3.519, None),  # 5: stop
    (-21.951, 1.424, (1.55032, 75.5)),
    (-8.208, 2.096, None),
    (10.873, 3.676, (1.55032, 75.5)),
    (-32.839, 0.05, None),
    (-56.671, 1.0, (1.84666, 23.8)),  # 10
    (8.367, 3.259, (1.7725, 49.6)),
    (124.293, 0.1, None),
    (7.775, 2.43, (1.7725, 49.6)),
    (15.057, 3.0, None),
    (INF, 1.9, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -6.89798e-04, -2.32004e-05, 6.59414e-07, -4.66118e-09),
    2: (-1.0, -4.96111e-04, -1.16038e-04, 6.549e-06, -4.9158e-08),
    3: (-1.0, -1.45785e-03, -8.37288e-05, 4.66001e-08, -3.99011e-07),
    4: (-1.0, -9.21826e-04, -2.13943e-05, -1.49741e-06, 2.91835e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-13")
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
