"""US11914221B2/embodiment-3: miniature camera lens, 5 elements, 3.39 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.39 / 2.03
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.224, None),  # 1: stop
    (1.34, 0.508, (1.5444, 55.82)),
    (7.124, 0.064, None),
    (-7.448, 0.23, (1.661, 20.53)),
    (65.904, 0.245, None),  # 5
    (16.211, 0.26, (1.661, 20.53)),
    (10.882, 0.486, None),
    (-4.695, 0.377, (1.5346, 55.69)),
    (-1.251, 0.52, None),
    (-7.165, 0.332, (1.5346, 55.69)),  # 10
    (1.44, 0.32, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.23796, -6.0531e-02, 4.6574e-01, -2.5889e+00, 8.279e+00, -1.7745e+01, 2.4129e+01, -1.9121e+01, 6.5458e+00, 0.0),
    3: (12.04, -2.7092e-01, 6.3312e-01, -1.8171e+00, 4.1897e+00, -5.8474e+00, 3.1128e+00, 0.0, 0.0, 0.0),
    4: (-88.853, -2.4855e-01, 1.7898e+00, -6.5485e+00, 1.7401e+01, -2.759e+01, 2.236e+01, -6.8876e+00, 0.0, 0.0),
    5: (-89.855, 5.3332e-02, -8.2091e-01, 1.4514e+01, -9.3344e+01, 3.3739e+02, -7.3354e+02, 9.4693e+02, -6.6881e+02, 1.991e+02),
    6: (48.765, -5.1426e-02, -3.3395e+00, 2.7717e+01, -1.4207e+02, 4.4643e+02, -8.5789e+02, 9.6651e+02, -5.7328e+02, 1.3327e+02),
    7: (8.1366, -8.8737e-02, -4.6571e-01, 3.8937e-01, 5.0213e+00, -2.7104e+01, 6.6233e+01, -8.836e+01, 6.2314e+01, -1.8066e+01),
    8: (-43.914, 1.5658e-01, -5.0942e-01, 1.121e+00, -9.6544e-01, -4.8021e-01, 1.8112e+00, -1.655e+00, 6.788e-01, -1.0623e-01),
    9: (-1.1029, 1.9243e-01, -1.6433e-01, 3.5186e-02, 6.0539e-01, -9.4884e-01, 6.2074e-01, -2.0763e-01, 3.5045e-02, -2.3702e-03),
    10: (11.616, -3.1322e-01, 1.9356e-01, 2.4306e-03, -1.2186e-01, 1.252e-01, -6.1482e-02, 1.6052e-02, -2.1427e-03, 1.1528e-04),
    11: (-8.7998, -1.8691e-01, 1.3356e-01, -5.5302e-02, -4.6094e-04, 1.3149e-02, -6.8721e-03, 1.6976e-03, -2.1029e-04, 1.0448e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914221B2/embodiment-3")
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
