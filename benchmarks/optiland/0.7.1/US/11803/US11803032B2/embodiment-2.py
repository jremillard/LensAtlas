"""US11803032B2/embodiment-2: miniature camera lens, 5 elements, 3.265 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.265 / 2.5
HALF_FIELD = 41.075

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (2.045, 1.1, (1.5444, 55.82)),
    (39.265, 0.156, None),
    (3.034, 0.22, (1.67, 19.39)),
    (2.838, 0.321, None),  # 5
    (-1.432, 0.299, (1.67, 19.39)),
    (-2.858, 0.03, None),
    (1.796, 0.525, (1.5444, 55.82)),
    (-2.707, 0.397, None),
    (8.158, 0.358, (1.5346, 55.69)),  # 10
    (1.112, 0.364, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-12.822, 1.1216e-01, 5.2026e-01, -8.3082e+00, 6.3407e+01, -3.0465e+02, 9.3086e+02, -1.7474e+03, 1.8335e+03, -8.2214e+02),
    3: (499.0, -4.5534e-01, 2.3662e+00, -1.975e+01, 1.101e+02, -3.9776e+02, 9.2864e+02, -1.3477e+03, 1.1038e+03, -3.8956e+02),
    4: (-99.069, -1.9533e-01, 2.1093e-01, -6.852e+00, 3.6444e+01, -1.0076e+02, 1.7622e+02, -1.9441e+02, 1.2255e+02, -3.3418e+01),
    5: (-74.745, 1.4916e-01, -2.7135e-01, -2.1695e+00, 9.7269e+00, -1.6647e+01, 1.2915e+01, -1.3661e+00, -4.3023e+00, 2.0166e+00),
    6: (-16.004, 5.1317e-02, 9.5174e-01, -2.9813e+00, 3.5324e+00, -1.7184e+00, 1.5829e+00, -3.9016e+00, 3.7629e+00, -1.2219e+00),
    7: (-13.084, -1.0604e-02, 2.0503e-02, 2.0239e+00, -8.1448e+00, 1.4176e+01, -1.3513e+01, 7.3736e+00, -2.1736e+00, 2.6923e-01),
    8: (-21.519, -3.843e-02, -2.8238e-01, 1.6106e+00, -3.3728e+00, 3.9204e+00, -2.755e+00, 1.1582e+00, -2.6756e-01, 2.6069e-02),
    9: (-0.19811, 9.1695e-02, -4.2843e-01, 7.9725e-01, -3.8876e-01, -1.6431e-01, 2.4867e-01, -1.0649e-01, 2.0749e-02, -1.57e-03),
    10: (-100.0, -3.5293e-01, -4.3045e-02, 4.0266e-01, -3.288e-01, 1.3003e-01, -2.8952e-02, 3.6494e-03, -2.3674e-04, 5.7742e-06),
    11: (-4.7599, -2.6799e-01, 2.2021e-01, -1.317e-01, 6.0478e-02, -2.0306e-02, 4.5878e-03, -6.4776e-04, 5.1332e-05, -1.7387e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11803032B2/embodiment-2")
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
