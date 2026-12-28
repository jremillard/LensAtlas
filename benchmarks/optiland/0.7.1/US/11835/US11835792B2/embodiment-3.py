"""US11835792B2/embodiment-3: miniature camera lens, 5 elements, 3.78 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.78 / 2.23
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.258, None),  # 1: stop
    (1.344, 0.61, (1.5444, 55.82)),
    (8.979, 0.078, None),
    (265.187, 0.2, (1.67, 19.39)),
    (5.175, 0.278, None),  # 5
    (-4.943, 0.353, (1.6501, 21.44)),
    (-4.769, 0.577, None),
    (2.952, 0.41, (1.64, 23.54)),
    (1.836, 0.24, None),
    (1.646, 0.679, (1.5444, 55.82)),  # 10
    (1.545, 0.25, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.546, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.28272, -4.4668e-03, 1.0369e-01, -8.0787e-01, 3.5627e+00, -1.0561e+01, 2.0011e+01, -2.3562e+01, 1.5549e+01, -4.3879e+00),
    3: (-40.297, -1.1662e-01, 1.1331e-01, -2.2734e-01, 9.0441e-01, -3.3921e+00, 7.2635e+00, -8.3589e+00, 4.4805e+00, -7.1932e-01),
    4: (-99.5, -5.8624e-02, 2.8195e-01, 5.7555e-01, -5.2427e+00, 2.0652e+01, -4.9575e+01, 7.4383e+01, -6.3403e+01, 2.3223e+01),
    5: (-64.593, 6.5333e-02, 5.0889e-01, -3.2858e+00, 2.2855e+01, -1.0337e+02, 2.9389e+02, -5.0532e+02, 4.827e+02, -1.9663e+02),
    6: (-15.717, -2.3136e-01, -9.7063e-02, 1.7822e+00, -1.3457e+01, 5.678e+01, -1.4337e+02, 2.1497e+02, -1.7459e+02, 5.8726e+01),
    7: (-14.436, -2.0574e-01, 1.6269e-01, -6.2519e-01, 2.7542e+00, -8.3322e+00, 1.6481e+01, -1.9704e+01, 1.3055e+01, -3.673e+00),
    8: (-44.841, -2.1966e-02, -3.4358e-02, -1.2859e-02, -6.6889e-02, 1.5175e-01, -1.4219e-01, 7.0368e-02, -1.7429e-02, 1.6805e-03),
    9: (-23.683, -1.1673e-01, 2.0535e-01, -2.9362e-01, 2.4187e-01, -1.2763e-01, 4.4083e-02, -9.5724e-03, 1.1792e-03, -6.2705e-05),
    10: (-11.85, -3.1783e-01, 2.1409e-01, -9.2895e-02, 3.054e-02, -7.3068e-03, 1.1835e-03, -1.202e-04, 6.8037e-06, -1.621e-07),
    11: (-2.7676, -2.6235e-01, 1.8915e-01, -1.0818e-01, 4.3249e-02, -1.1332e-02, 1.8738e-03, -1.8616e-04, 1.0059e-05, -2.2567e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11835792B2/embodiment-3")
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
