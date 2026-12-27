"""US11774711B2/embodiment-4: wide-angle lens, 5 elements, 2.667 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.667 / 2.28
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.031, None),  # 1: stop
    (2.973, 0.616, (1.5444, 55.82)),
    (-4.01, 0.172, None),
    (6.954, 0.24, (1.67, 19.39)),
    (25.839, 0.127, None),  # 5
    (-1.343, 0.829, (1.5346, 55.69)),
    (-0.902, 0.053, None),
    (9.3, 0.346, (1.67, 19.39)),
    (1.977, 0.109, None),
    (1.049, 0.475, (1.5346, 55.69)),  # 10
    (0.739, 0.376, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.478, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (15.102, -2.1745e-01, 1.6134e+00, -3.5455e+01, 4.1265e+02, -2.9588e+03, 1.3096e+04, -3.4835e+04, 5.0929e+04, -3.1402e+04),
    3: (9.2754, -3.4965e-01, -9.2552e-02, 4.8354e+00, -5.2526e+01, 3.1479e+02, -1.113e+03, 2.3246e+03, -2.6707e+03, 1.3063e+03),
    4: (-91.813, -4.0373e-01, 3.4916e-01, -6.4907e+00, 4.5256e+01, -1.9887e+02, 5.5252e+02, -9.1056e+02, 7.9181e+02, -2.7266e+02),
    5: (80.369, -1.199e-01, -1.0062e-01, 2.1555e-01, 1.5476e-01, -4.5875e-01, -1.1608e+01, 3.9457e+01, -4.617e+01, 1.8728e+01),
    6: (-2.5606, -3.3413e-02, 1.4735e+00, -1.1756e+01, 6.8591e+01, -2.3062e+02, 4.4455e+02, -4.8815e+02, 2.8475e+02, -6.8623e+01),
    7: (-0.84035, 7.119e-02, -3.2902e-01, 2.8701e+00, -9.7663e+00, 1.8786e+01, -2.1758e+01, 1.4909e+01, -5.4337e+00, 7.9051e-01),
    8: (-95.17, -1.0105e-01, 1.3997e-01, -4.9483e-02, -4.1658e-01, 7.3348e-01, -5.5995e-01, 1.999e-01, -2.4907e-02, -7.8871e-04),
    9: (-1.4043, -3.2899e-01, 5.6959e-01, -7.496e-01, 6.3005e-01, -3.4638e-01, 1.2397e-01, -2.7682e-02, 3.4879e-03, -1.8904e-04),
    10: (-1.2997, -8.2404e-01, 1.0474e+00, -9.4957e-01, 5.57e-01, -2.069e-01, 4.852e-02, -6.9796e-03, 5.6334e-04, -1.9567e-05),
    11: (-3.1251, -3.6598e-01, 4.4079e-01, -3.7129e-01, 2.0955e-01, -7.9511e-02, 1.985e-02, -3.1042e-03, 2.7395e-04, -1.0353e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774711B2/embodiment-4")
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
