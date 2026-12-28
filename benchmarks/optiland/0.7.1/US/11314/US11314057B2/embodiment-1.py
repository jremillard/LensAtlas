"""US11314057B2/embodiment-1: miniature camera lens, 6 elements, 3.262 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.262 / 1.9
HALF_FIELD = 39.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (1.73, 0.565, (1.5457, 55.95)),
    (2.405, 0.039, None),
    (2.645, 0.199, (1.6664, 20.4)),
    (2.565, 0.16, None),  # 5
    (11.945, 0.35, (1.5457, 55.95)),
    (11.798, 0.089, None),
    (21.279, 0.219, (1.6664, 20.4)),
    (7.178, 0.107, None),
    (-14.775, 0.596, (1.5457, 55.95)),  # 10
    (-1.113, 0.984, None),
    (-12.98, 0.203, (1.5137, 56.26)),
    (1.712, 0.348, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.431, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12614, 1.6394e-04, 4.7775e-02, -1.3474e-01, 3.3155e-01, -3.8717e-01, 2.2287e-01, -3.2178e-02),
    3: (-21.162, -1.7382e-01, 4.338e-01, -4.5212e-01, 4.7808e-01, -2.2228e-01, -1.6616e-01, -2.5923e-01),
    4: (-8.0834, -3.4119e-01, 6.8154e-01, -4.295e-01, -3.1921e-02, 3.8611e-02, -2.2083e-01, -8.826e-02),
    5: (-1.3939, -1.4083e-01, 5.8737e-01, -9.1157e-01, 1.461e+00, -2.2435e+00, 1.8046e+00, -4.2331e-01),
    6: (202.12, -1.4078e-01, -7.0794e-02, 2.59e-01, -1.0921e+00, 1.4966e+00, -1.1906e+00, -2.844e-01),
    7: (48.382, -2.4644e-01, -2.6544e-01, 1.2593e+00, -2.8124e+00, 2.5904e+00, -1.1133e+00, 1.0575e-01),
    8: (-379.32, -4.4377e-01, 1.2896e-01, 1.3267e-01, 4.7162e-01, -2.113e+00, 2.0896e+00, -5.6553e-01),
    9: (28.435, -2.7982e-01, 2.3468e-02, 3.1939e-01, -4.2062e-01, 1.8024e-01, -2.6259e-02, 1.5089e-03),
    10: (114.83, -1.6871e-02, -8.3754e-02, -5.3207e-02, 3.2511e-01, -3.8424e-01, 1.6128e-01, -1.7645e-02),
    11: (-1.6226, -4.0758e-02, -1.7795e-02, -9.9979e-02, 1.5065e-01, -9.2708e-02, 1.9945e-02, 4.4519e-04),
    12: (28.53, -2.8036e-01, 1.0833e-01, 2.1913e-03, -1.5977e-02, 4.4e-03, -4.6727e-04, 1.4613e-05),
    13: (-7.6483, -1.8036e-01, 1.0762e-01, -4.5041e-02, 1.3634e-02, -2.6832e-03, 2.7417e-04, -9.3092e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314057B2/embodiment-1")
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
