"""US11366291B2/embodiment-9: miniature camera lens, 3 elements, 1.976 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.976 / 2.44
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.032, None),  # 1: stop
    (1.142, 0.462, (1.5444, 55.82)),
    (-3.277, 0.304, None),
    (-0.722, 0.257, (1.6449, 22.54)),
    (-2.515, 0.184, None),  # 5
    (0.769, 0.822, (1.5444, 55.82)),
    (1.195, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0031035, -1.9625e-01, -1.6911e+00, 3.1075e+01, -6.4128e+02, 7.7405e+03, -5.8438e+04, 2.648e+05, -6.6051e+05, 6.8673e+05),
    3: (12.177, -7.3386e-01, -6.3273e-01, 6.1439e+00, -1.9727e+02, 2.4209e+03, -1.6585e+04, 6.6328e+04, -1.455e+05, 1.3409e+05),
    4: (0.31473, -2.0873e+00, 2.2366e+01, -2.0744e+02, 1.5417e+03, -5.2233e+03, 6.3392e+02, 4.7028e+04, -1.2465e+05, 1.0237e+05),
    5: (7.9415, -3.6511e+00, 2.7135e+01, -1.6139e+02, 8.0562e+02, -2.7955e+03, 7.07e+03, -1.3195e+04, 1.5928e+04, -8.882e+03),
    6: (-9.1341, -7.6838e-01, 1.4834e+00, -1.6973e+00, 1.6964e+00, -1.981e+00, 2.0021e+00, -1.2565e+00, 4.1574e-01, -5.5562e-02),
    7: (-1.0371, -4.4861e-01, 1.1245e-01, 4.5393e-01, -8.4913e-01, 7.8323e-01, -4.3075e-01, 1.4116e-01, -2.5305e-02, 1.9023e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366291B2/embodiment-9")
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
