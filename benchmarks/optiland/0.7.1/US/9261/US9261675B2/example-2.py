"""US9261675B2/example-2: miniature camera lens, 5 elements, 3.774 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.774 / 2.27
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.517, 0.532, (1.544, 55.57)),
    (-9.324, 0.066, None),
    (-5.469, 0.243, (1.639, 23.25)),
    (5.471, 0.303, None),  # 5
    (8.463, 0.26, (1.639, 23.25)),
    (8.684, 0.458, None),
    (-1.598, 0.484, (1.535, 55.66)),
    (-0.795, 0.345, None),
    (-15.718, 0.376, (1.535, 55.66)),  # 10
    (1.343, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.86, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1978, -3.534e-02, 6.089e-02, -2.966e-01, 4.244e-01, -3.55e-01, 4.786e-02),
    3: (0.0, -1.021e-01, 5.811e-01, -1.874e+00, 3.535e+00, -3.847e+00, 1.667e+00),
    4: (0.0, -7.955e-02, 9.173e-01, -2.702e+00, 4.988e+00, -5.214e+00, 2.21e+00),
    5: (-1.638, -1.088e-01, 4.886e-01, -1.394e+00, 2.401e+00, -2.561e+00, 9.662e-01),
    6: (0.0, -3.914e-01, 1.264e-01, -8.192e-01, 1.424e+00, -1.17e+00, 4.154e-01),
    7: (0.0, -2.374e-01, 5.316e-02, -1.494e-01, 1.793e-01, 1.21e-02, 3.133e-02),
    8: (0.0, -1.328e-02, 1.946e-01, -9.674e-02, -1.301e-01, 1.995e-01, -7.804e-02),
    9: (-2.366, -1.11e-01, 8.742e-02, 1.052e-02, 1.796e-02, -2.484e-02, 4.556e-03),
    10: (0.0, -3.108e-02, -1.837e-02, 1.1e-02, -2.594e-03, 3.787e-04, -2.828e-05),
    11: (-9.659, -8.148e-02, 2.881e-02, -1.037e-02, 2.2e-03, -2.538e-04, 9.825e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261675B2/example-2")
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
