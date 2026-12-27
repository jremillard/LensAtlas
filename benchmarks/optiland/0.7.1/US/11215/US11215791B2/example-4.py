"""US11215791B2/example-4: wide-angle lens, 6 elements, 2.75 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.75 / 2
HALF_FIELD = 59.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4, (1.535, 55.66)),  # 1
    (14.6533, 0.622, None),
    (INF, 0.066, None),  # 3: stop
    (4.5706, 0.28, (1.661, 20.37)),
    (3.6192, 0.092, None),  # 5
    (11.7034, 0.694, (1.535, 55.66)),
    (-1.8407, 0.03, None),
    (2.6467, 0.31, (1.661, 20.37)),
    (1.9885, 0.419, None),
    (-2.9384, 1.06, (1.535, 55.66)),  # 10
    (-0.8951, 0.05, None),
    (1.951, 0.53, (1.661, 20.37)),
    (0.7747, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.6323, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 9.123512e-02, -3.344266e-02, 9.211933e-03, 1.169226e-04, -1.208013e-03, 1.520259e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.360645e-01, -4.291531e-02, -6.515641e-02, 1.482331e-01, -1.342811e-01, 5.219125e-02, -7.304495e-03, 0.0, 0.0),
    4: (0.0, -4.742371e-02, -2.120463e-01, 8.416458e-01, -2.739218e+00, 4.324196e+00, -2.867773e+00, 0.0, 0.0, 0.0),
    5: (0.0, -4.051379e-02, -1.145795e-01, -9.435202e-02, 7.871447e-01, -1.572537e+00, 1.412516e+00, -5.142848e-01, 0.0, 0.0),
    6: (0.0, -1.114062e-02, -1.104695e-01, 4.337941e-03, 2.856711e-01, -2.589755e-01, 7.336785e-02, 0.0, 0.0, 0.0),
    7: (0.00225777, -4.162639e-02, -1.549286e-02, 1.077005e-01, -3.817937e-01, 6.62873e-01, -5.636296e-01, 2.13464e-01, -1.899911e-02, 0.0),
    8: (0.0, -1.003042e-01, 2.977065e-02, -1.039876e-01, 2.079562e-01, -1.74383e-01, 6.291173e-02, -5.381873e-03, -1.480729e-03, 0.0),
    9: (0.0, -7.28964e-02, -2.167052e-02, -1.551444e-02, 7.900214e-02, -7.7564e-02, 3.536905e-02, -8.015245e-03, 7.254899e-04, 0.0),
    10: (0.0, 1.007375e-01, -5.17389e-02, 2.702114e-02, -7.33099e-03, 2.968235e-03, -1.514725e-03, 3.521523e-04, -2.805287e-05, 0.0),
    11: (-3.048044, 1.558834e-02, -1.246545e-01, 1.770526e-01, -1.456107e-01, 7.766321e-02, -2.529032e-02, 4.798692e-03, -4.884715e-04, 2.067404e-05),
    12: (-0.4264429, -1.450524e-01, 5.392497e-02, -4.502592e-02, 3.063344e-02, -1.360784e-02, 3.768048e-03, -6.272151e-04, 5.773216e-05, -2.270161e-06),
    13: (-4.418604, -2.489929e-02, -1.355824e-02, 1.221598e-02, -4.995542e-03, 1.252192e-03, -2.033435e-04, 2.095615e-05, -1.251673e-06, 3.314183e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215791B2/example-4")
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
