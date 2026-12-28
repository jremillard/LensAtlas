"""US11480772B2/embodiment-2: miniature camera lens, 5 elements, 3.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.2
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.15, 0.601, (1.5444, 55.82)),
    (6.524, 0.019, None),
    (9.272, 0.2, (1.67, 19.39)),
    (3.826, 0.315, None),  # 5
    (-6.812, 0.282, (1.67, 19.39)),
    (-37.623, 0.203, None),
    (-43.193, 1.037, (1.5444, 55.82)),
    (-0.828, 0.12, None),
    (-1.055, 0.522, (1.5438, 56.03)),  # 10
    (1.868, 0.257, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0032462, -1.6201e-02, 1.9838e-01, -1.4433e+00, 4.5362e+00, -7.9306e+00, 7.4694e+00, -5.8272e+00, 6.2167e+00, -4.0888e+00),
    3: (-485.38, -3.5317e-02, -5.9054e-01, 4.8359e+00, -1.6459e+01, 3.1814e+01, -3.9046e+01, 2.6128e+01, -1.1898e+01, 9.6219e+00),
    4: (167.25, -1.7167e-01, 6.4925e-01, -8.117e-02, -7.5649e-01, -2.6851e-01, -1.7377e+00, 1.353e+01, -2.6903e+01, 1.3821e+01),
    5: (28.088, -1.1159e-01, 2.5494e+00, -2.4372e+01, 1.4218e+02, -4.6343e+02, 6.956e+02, 1.4032e+02, -1.7903e+03, 1.5896e+03),
    6: (4.089, -4.338e-01, 1.4247e+00, -1.2444e+01, 6.2973e+01, -1.8834e+02, 3.0139e+02, -2.1442e+02, 7.1485e+01, -1.1723e+02),
    7: (890.12, -3.0498e-01, 8.3943e-02, 8.8178e-01, -3.3956e+00, 6.0483e+00, -3.8872e+00, -6.075e-01, 6.3128e-01, 4.6839e-01),
    8: (625.98, -2.0785e-01, 2.8283e-01, -5.275e-01, 7.2604e-01, -4.8481e-01, 1.5295e-01, -1.9386e-02, -9.724e-03, 5.9736e-03),
    9: (-1.1641, 4.2531e-01, -6.0517e-01, 6.8823e-01, -4.9485e-01, 2.1102e-01, -4.8638e-02, 4.7141e-03, 7.131e-06, -1.0266e-05),
    10: (-5.0116, -7.8458e-02, 7.1929e-02, -2.3394e-02, 4.0626e-03, -9.1002e-04, 2.8948e-04, -2.9288e-05, -1.7472e-06, -1.2799e-07),
    11: (-12.822, -9.3494e-02, 7.9356e-02, -4.9408e-02, 1.9364e-02, -4.7907e-03, 6.929e-04, -4.4723e-05, -8.205e-07, 1.9166e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480772B2/embodiment-2")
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
