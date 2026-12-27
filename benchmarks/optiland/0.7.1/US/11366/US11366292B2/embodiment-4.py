"""US11366292B2/embodiment-4: miniature camera lens, 3 elements, 2.174 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.174 / 2.41
HALF_FIELD = 38.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.462, None),  # 1: stop
    (2.11, 0.519, (1.5444, 55.82)),
    (-1.76, 0.38, None),
    (-0.748, 0.311, (1.661, 20.53)),
    (-1.761, 0.221, None),  # 5
    (0.792, 0.732, (1.5346, 55.69)),
    (1.069, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.408, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-80.051, 1.0253e+00, -1.2071e+01, 7.9198e+01, -2.8371e+02, -6.6075e+01, 4.7762e+03, -1.8436e+04, 3.0368e+04, -1.8963e+04),
    3: (-84.755, -2.4274e+00, 2.3775e+01, -2.4405e+02, 1.7258e+03, -8.0857e+03, 2.6275e+04, -6.3545e+04, 1.07e+05, -8.5595e+04),
    4: (-6.1492, -3.171e+00, 3.6993e+01, -4.0616e+02, 3.5507e+03, -2.1096e+04, 8.246e+04, -2.0394e+05, 2.9025e+05, -1.8183e+05),
    5: (-98.687, -3.9189e+00, 2.911e+01, -1.5534e+02, 5.96e+02, -1.4212e+03, 1.7784e+03, -3.9481e+02, -1.5212e+03, 1.222e+03),
    6: (-8.4477, -4.7576e-01, 9.9562e-01, -1.3953e+00, 1.273e+00, -7.3628e-01, 2.6357e-01, -5.5969e-02, 6.4176e-03, -3.0539e-04),
    7: (-1.9102, -5.8852e-01, 8.5765e-01, -9.6316e-01, 7.8665e-01, -4.5654e-01, 1.7977e-01, -4.5059e-02, 6.4241e-03, -3.9541e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366292B2/embodiment-4")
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
