"""US7751128B2/example-2: wide-angle lens, 3 elements, 2.06 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.06 / 2.8
HALF_FIELD = 54.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-57.234, 0.9, (1.56384, 60.31)),  # 1
    (2.306, 2.3, None),
    (1694.562, 1.3, (1.5834, 30.23)),
    (-3.0, 1.32, None),
    (INF, 1.06, None),  # 5: stop
    (-24.877, 1.07, (1.53048, 55.72)),
    (-1.924, 1.5, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 1.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.17911479e-03, 2.4608103235e-03, -9.69586913443e-04, 1.87578094609e-04),
    4: (0.0, 2.24820452568e-02, -2.67950619e-03, 7.66535990629e-05, 1.14811227355e-04),
    6: (0.0, -3.49790657e-03, -1.19380849927e-02, 3.31416138898e-02, -8.63721527112e-03),
    7: (0.0, 1.61037276e-02, 1.17865095923e-02, -7.3996909961e-03, 6.41080451032e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7751128B2/example-2")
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
