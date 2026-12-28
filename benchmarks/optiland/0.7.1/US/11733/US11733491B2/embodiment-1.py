"""US11733491B2/embodiment-1: wide-angle lens, 6 elements, 2.664 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.664 / 2.4
HALF_FIELD = 50.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.264, None),  # 1: stop
    (5.025, 0.204, (1.6701, 19.39)),
    (6.034, 0.11, None),
    (26.766, 0.453, (1.5661, 37.71)),
    (-1.415, 0.03, None),  # 5
    (59.552, 0.2, (1.6701, 19.39)),
    (2.214, 0.185, None),
    (3.631, 0.349, (1.5444, 55.82)),
    (3.481, 0.438, None),
    (-1.653, 0.625, (1.5346, 55.69)),  # 10
    (-0.682, 0.03, None),
    (1.672, 0.515, (1.6701, 19.39)),
    (0.721, 0.52, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.641, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-86.646, 1.7517e-02, -2.0771e-01, 1.8366e+00, -1.4163e+01, 7.2756e+01, -2.3641e+02, 4.766e+02, -5.4044e+02, 2.6431e+02),
    3: (-89.901, -3.7871e-02, -4.0438e-01, 1.0821e+01, -1.4102e+02, 1.1192e+03, -5.4313e+03, 1.5877e+04, -2.5615e+04, 1.7622e+04),
    4: (99.0, -2.0522e-01, 3.2317e-02, -3.4991e+00, 4.9393e+01, -4.1972e+02, 2.1829e+03, -6.7087e+03, 1.1241e+04, -7.8044e+03),
    5: (-0.023235, 1.9331e-01, -2.8578e+00, 1.6058e+01, -7.6289e+01, 2.7706e+02, -7.0658e+02, 1.1701e+03, -1.1281e+03, 4.8756e+02),
    6: (-99.0, 1.1127e-01, -1.5481e+00, 6.4294e+00, -2.3761e+01, 7.0424e+01, -1.4544e+02, 1.891e+02, -1.3768e+02, 4.2796e+01),
    7: (-32.367, 9.2513e-02, 3.0914e-03, -1.4108e+00, 4.0798e+00, -4.8573e+00, 2.7501e-01, 5.7725e+00, -5.8326e+00, 1.8461e+00),
    8: (-54.258, -3.2413e-01, 6.681e-01, -2.7383e+00, 9.37e+00, -2.2255e+01, 3.2638e+01, -2.7006e+01, 1.1387e+01, -1.8713e+00),
    9: (-15.086, -2.4259e-01, 2.7776e-01, -4.6468e-01, 2.8256e-01, 7.1754e-01, -2.1244e+00, 2.3389e+00, -1.1942e+00, 2.3578e-01),
    10: (-5.5683, -4.1714e-02, -1.943e-01, 1.3663e+00, -4.5689e+00, 8.744e+00, -9.8262e+00, 6.4501e+00, -2.2968e+00, 3.4274e-01),
    11: (-3.6039, -4.8462e-01, 1.1311e+00, -2.8685e+00, 5.5823e+00, -7.5805e+00, 6.7243e+00, -3.5895e+00, 1.0332e+00, -1.2269e-01),
    12: (-0.57038, -1.4693e-01, 6.5172e-02, -8.9837e-02, 9.12e-02, -5.4547e-02, 1.9563e-02, -4.1733e-03, 4.883e-04, -2.4085e-05),
    13: (-4.9713, 1.2386e-02, -6.6389e-02, 5.1664e-02, -2.2675e-02, 6.2213e-03, -1.087e-03, 1.1749e-04, -7.1701e-06, 1.8917e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733491B2/embodiment-1")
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
