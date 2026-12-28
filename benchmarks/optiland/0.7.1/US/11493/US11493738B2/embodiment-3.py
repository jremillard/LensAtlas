"""US11493738B2/embodiment-3: miniature camera lens, 5 elements, 3.266 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.266 / 1.99
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.175, None),  # 1: stop
    (1.455, 0.493, (1.5444, 55.82)),
    (20.899, 0.083, None),
    (-18.62, 0.23, (1.661, 20.53)),
    (7.418, 0.276, None),  # 5
    (7.479, 0.248, (1.6153, 25.94)),
    (4.179, 0.216, None),
    (-3.383, 0.635, (1.5444, 55.82)),
    (-1.2, 0.381, None),
    (3.409, 0.581, (1.5346, 55.69)),  # 10
    (1.069, 0.415, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-18.283, 6.771e-01, -2.0312e+00, 4.8373e+00, -7.0378e+00, -1.7647e-01, 2.3548e+01, -4.888e+01, 4.5202e+01, -1.6437e+01),
    3: (-9565.7, -8.896e-02, -2.2829e-01, 1.5864e+00, -4.8396e+00, 2.951e+00, 1.9912e+01, -5.898e+01, 6.6922e+01, -2.8281e+01),
    4: (356.11, -9.0853e-02, 6.578e-01, -7.8895e-01, 7.8829e-01, -3.7575e+00, 1.5579e+01, -3.2993e+01, 3.6437e+01, -1.6522e+01),
    5: (-289.01, 6.3406e-02, 2.1304e-01, 1.8969e-01, 5.5074e+00, -5.2587e+01, 2.0056e+02, -4.0018e+02, 4.146e+02, -1.765e+02),
    6: (-25.651, -3.2385e-01, -1.0245e+00, 7.5588e+00, -2.8025e+01, 5.7679e+01, -5.3184e+01, -1.3753e+01, 6.8195e+01, -3.9918e+01),
    7: (-158.11, 1.6662e-02, -1.2352e+00, 4.2153e+00, -8.3411e+00, 8.0577e+00, 2.1283e+00, -1.3238e+01, 1.1907e+01, -3.6279e+00),
    8: (2.1365, -4.2222e-02, 8.903e-02, -5.6023e-01, 1.235e+00, -1.7909e+00, 2.6411e+00, -2.7e+00, 1.3734e+00, -2.5786e-01),
    9: (-2.3003, -2.3757e-01, 4.6481e-01, -9.5022e-01, 1.2361e+00, -8.8103e-01, 1.8674e-01, 2.5611e-01, -2.2113e-01, 5.3465e-02),
    10: (-112.68, -2.9008e-01, 2.0196e-01, -8.7728e-02, 2.3396e-02, -2.4802e-03, -5.0582e-04, 2.0123e-04, -2.1282e-05, 5.2849e-07),
    11: (-6.0614, -1.3976e-01, 8.872e-02, -4.1072e-02, 1.2431e-02, -2.3293e-03, 2.2015e-04, 5.9221e-07, -2.0322e-06, 1.2781e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493738B2/embodiment-3")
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
