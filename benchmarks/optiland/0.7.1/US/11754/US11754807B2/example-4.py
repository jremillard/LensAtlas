"""US11754807B2/example-4: miniature camera lens, 4 elements, 2.49 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.49 / 2.2
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.2214, 0.3582, (1.544, 55.93)),
    (4.1398, 0.2707, None),
    (-20.3883, 0.2936, (1.671, 19.24)),
    (10.4024, 0.1366, None),  # 5
    (-1.5273, 0.4813, (1.535, 55.69)),
    (-0.6945, 0.03, None),
    (1.3903, 0.38, (1.535, 55.69)),
    (0.6306, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.7069, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5708032, 5.375971e-01, -1.587157e+01, 2.567906e+02, -2.557248e+03, 1.611617e+04, -6.472253e+04, 1.605154e+05, -2.243029e+05, 1.351544e+05),
    3: (-0.01951406, -9.214543e-02, -8.103435e+00, 1.67745e+02, -2.083821e+03, 1.549265e+04, -7.092083e+04, 1.958281e+05, -2.994842e+05, 1.950918e+05),
    4: (6.728139, -1.068658e+00, 8.913027e+00, -1.046275e+02, 2.605856e+02, 4.638029e+03, -5.048121e+04, 2.229619e+05, -4.765353e+05, 4.052004e+05),
    5: (65.98646, -4.741737e-01, 6.933067e+00, -9.987711e+01, 8.263281e+02, -4.330121e+03, 1.43966e+04, -2.947032e+04, 3.393274e+04, -1.682114e+04),
    6: (0.855446, 4.384846e-01, 1.254507e+00, -6.20959e+00, 2.12102e+01, -5.041536e+01, 6.478168e+01, -3.209583e+01, 0.0, 0.0),
    7: (-6.206285, -3.997193e+00, 3.842307e+01, -2.603389e+02, 1.224483e+03, -3.901635e+03, 8.235683e+03, -1.094051e+04, 8.231888e+03, -2.664944e+03),
    8: (-60.0, -1.835448e+00, 1.438755e+01, -8.174367e+01, 2.997097e+02, -7.199751e+02, 1.12379e+03, -1.094626e+03, 6.026591e+02, -1.427368e+02),
    9: (-5.852191, -6.968965e-01, 2.025294e+00, -5.122504e+00, 9.112584e+00, -1.094663e+01, 8.617647e+00, -4.239675e+00, 1.177557e+00, -1.404405e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11754807B2/example-4")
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
