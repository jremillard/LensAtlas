"""US9678306B2/example-6: miniature camera lens, 5 elements, 2.89 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2.4
HALF_FIELD = 38.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.082, None),  # 1: stop
    (1.65, 0.327, (1.544, 55.57)),
    (2.07, 0.056, None),
    (1.541, 0.362, (1.544, 55.57)),
    (100.0, 0.06, None),  # 5
    (-4.236, 0.238, (1.614, 25.58)),
    (8.533, 0.256, None),
    (INF, 0.247, (1.544, 55.57)),
    (INF, 0.16, None),
    (-21.346, 0.438, (1.544, 55.57)),  # 10
    (-0.844, 0.109, None),
    (-135.9967, 0.416, (1.535, 56.16)),
    (0.7786, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.55, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.29, 2.958e-01, -9.136e-01, 1.64e+00, -2.593e+00, 9.089e-01, -1.764e-01),
    3: (0.0, -4.099e-01, -5.44e-01, -7.154e-01, 4.192e+00, -8.083e+00, 6.222e+00),
    4: (0.0, -2.689e-01, -5.814e-01, 1.263e+00, -9.464e+00, 2.101e+01, -1.542e+01),
    5: (0.0, -2.069e-01, 4.326e-02, 4.9e-01, -4.335e+00, 6.476e+00, -3.175e+00),
    6: (5.538, -3.478e-01, 1.757e-01, 2.111e+00, -4.793e+00, 3.34e+00, 0.0),
    7: (100.0, -9.472e-02, 1.466e-02, 5.382e-01, -8.175e-01, 4.048e-01, 0.0),
    8: (0.0, -1.473e-01, 1.786e-01, -1.017e+00, 2.452e+00, -2.755e+00, 1.2e+00),
    9: (0.0, -3.547e-01, 1.221e-01, 2.372e-02, 8.709e-02, 0.0, 0.0),
    10: (0.0, -1.391e-01, -4.513e-02, 1.039e-01, -2.864e-02, 0.0, 0.0),
    11: (-5.837, -1.552e-01, 4.855e-01, -7.654e-01, 6.182e-01, -2.207e-01, 2.447e-02),
    12: (0.0, -1.811e-01, -1.755e-02, 4.982e-02, -3.238e-03, -6.735e-04, -1.023e-03),
    13: (-5.776, -1.711e-01, 1.014e-01, -4.802e-02, 1.455e-02, -2.532e-03, 1.828e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678306B2/example-6")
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
