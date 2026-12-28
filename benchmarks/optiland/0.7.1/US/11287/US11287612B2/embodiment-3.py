"""US11287612B2/embodiment-3: miniature camera lens, 6 elements, 3.625 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.625 / 2.6
HALF_FIELD = 41.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (3.003, 0.429, (1.5439, 55.95)),
    (-16.257, 0.05, None),
    (72.806, 0.504, (1.5439, 55.95)),
    (-2.511, 0.474, None),  # 5
    (-1.395, 0.3, (1.5843, 28.25)),
    (-0.983, 0.05, None),
    (-1.564, 0.283, (1.6713, 19.24)),
    (2.898, 0.116, None),
    (2.005, 0.924, (1.6509, 21.52)),  # 10
    (-6.593, 0.421, None),
    (9.708, 0.41, (1.5672, 37.49)),
    (1.328, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.19, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.278, -9.7387e-02, -1.0118e-02, -2.4818e-01, 4.0095e-01, -9.1658e-02, 9.2827e-02, -3.5063e-01, 0.0, 0.0),
    3: (0.0, -1.0555e-01, 1.8396e-02, 1.0119e-01, 6.6209e-03, 2.642e-01, 1.7717e-01, -6.4355e-03, 0.0, 0.0),
    4: (0.0, -5.1442e-02, -1.8685e-02, 2.1602e-01, -5.102e-01, 8.0639e-01, -7.2423e-02, 2.6856e-02, 0.0, 0.0),
    5: (0.0, -1.2828e-01, -2.5237e-02, -1.8108e-01, 5.3688e-01, -6.0373e-01, 3.5761e-02, 4.1662e-01, 0.0, 0.0),
    6: (-0.26733, -2.8114e-01, 3.2487e-01, -6.9604e-02, 5.321e-01, -7.1612e-01, 4.0326e-01, -9.281e-02, 0.0, 0.0),
    7: (-6.1517, -1.3284e-01, 3.5429e-02, 2.5253e-02, -2.7423e-02, -1.8572e-02, 9.8269e-02, -7.1436e-02, 0.0, 0.0),
    8: (-16.211, 3.0826e-02, 7.9811e-03, -3.955e-01, 4.6827e-01, -4.9595e-01, 3.2381e-01, -1.6069e-01, 0.0, 0.0),
    9: (0.0, -4.7047e-01, 6.8781e-01, -7.799e-01, 5.3502e-01, -1.9665e-01, 6.7751e-03, 1.4198e-02, 0.0, 0.0),
    10: (0.0, -2.8679e-01, 1.7846e-01, -1.1352e-01, -2.4122e-02, 9.3092e-02, -5.8608e-02, 1.1536e-02, 0.0, 0.0),
    11: (1.0718, 1.2658e-01, -8.3471e-02, -4.2577e-03, 2.0413e-02, -7.9572e-03, 1.3244e-03, -8.6043e-05, 0.0, 0.0),
    12: (0.0, -2.982e-01, 2.6995e-01, -1.2314e-01, -1.5442e-02, 3.7828e-02, -1.5449e-02, 2.9919e-03, -2.8889e-04, 1.1196e-05),
    13: (-5.6499, -2.0518e-01, 1.8308e-01, -1.0467e-01, 3.6399e-02, -7.9224e-03, 1.0519e-03, -7.5049e-05, 1.5702e-06, 7.2984e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287612B2/embodiment-3")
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
