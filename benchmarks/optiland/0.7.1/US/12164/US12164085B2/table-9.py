"""US12164085B2/table-9: miniature camera lens, 5 elements, 3.589 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.589 / 2.23
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.228, None),  # 1: stop
    (1.262, 0.543, (1.5444, 55.82)),
    (5.467, 0.038, None),
    (11.68, 0.23, (1.661, 20.53)),
    (3.887, 0.405, None),  # 5
    (-7.08, 0.486, (1.5444, 55.82)),
    (-14.216, 0.32, None),
    (20.305, 0.47, (1.5444, 55.82)),
    (-1.698, 0.377, None),
    (-4.607, 0.341, (1.5346, 55.69)),  # 10
    (1.531, 0.433, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.13795, -4.7312e-02, 4.4041e-01, -3.7315e+00, 2.0324e+01, -7.1426e+01, 1.5703e+02, -2.0934e+02, 1.5453e+02, -4.862e+01),
    3: (-62.657, -2.9448e-01, 4.4811e-01, -1.5672e+00, 1.6282e+01, -8.4242e+01, 2.3367e+02, -3.6933e+02, 3.149e+02, -1.1315e+02),
    4: (12.764, -2.8563e-01, 5.1621e-01, 3.025e-01, 4.0351e+00, -3.8208e+01, 1.2531e+02, -2.1237e+02, 1.8881e+02, -7.0631e+01),
    5: (-60.932, 9.6631e-02, 8.0222e-01, -6.5048e+00, 4.8498e+01, -2.2173e+02, 6.15e+02, -1.0094e+03, 9.077e+02, -3.4578e+02),
    6: (-122.05, -2.5469e-01, 2.6153e-01, -3.1362e+00, 2.1877e+01, -8.7362e+01, 2.065e+02, -2.8884e+02, 2.2263e+02, -7.2557e+01),
    7: (-527.88, -1.9804e-01, -8.6631e-02, -9.4858e-02, 1.193e+00, -3.5978e+00, 5.6968e+00, -5.1319e+00, 2.5079e+00, -5.038e-01),
    8: (-81.798, 1.5339e-01, -6.5317e-01, 1.3789e+00, -2.1388e+00, 2.1737e+00, -1.4579e+00, 6.0894e-01, -1.3965e-01, 1.3448e-02),
    9: (-0.12525, 4.0034e-01, -8.1596e-01, 1.3308e+00, -1.3394e+00, 8.3863e-01, -3.298e-01, 7.9536e-02, -1.077e-02, 6.2905e-04),
    10: (3.9968, -1.7057e-01, -2.8411e-01, 6.7096e-01, -5.4243e-01, 2.4213e-01, -6.5636e-02, 1.0813e-02, -1.0012e-03, 4.0253e-05),
    11: (-9.2459, -1.8732e-01, 7.4069e-02, 1.7217e-02, -3.4702e-02, 1.7973e-02, -5.0735e-03, 8.3669e-04, -7.5596e-05, 2.901e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12164085B2/table-9")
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
