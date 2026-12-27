"""US11733493B2/embodiment-4: miniature camera lens, 5 elements, 3.628 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.628 / 2.4
HALF_FIELD = 41.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.149, None),  # 1: stop
    (1.512, 0.55, (1.5444, 55.82)),
    (268.376, 0.037, None),
    (192.733, 0.343, (1.661, 20.53)),
    (2.977, 0.289, None),  # 5
    (7.386, 0.446, (1.5444, 55.82)),
    (22.156, 0.51, None),
    (-23.275, 0.602, (1.5346, 55.69)),
    (-1.632, 0.337, None),
    (16.004, 0.58, (1.5346, 55.69)),  # 10
    (1.067, 0.389, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3057, 3.599e-02, 1.6297e-01, -1.623e+00, 9.7805e+00, -3.7127e+01, 8.8399e+01, -1.2852e+02, 1.0426e+02, -3.6242e+01),
    3: (1120.6, -9.0327e-02, 3.4541e-01, -1.2072e+00, 4.0053e+00, -9.6903e+00, 1.0511e+01, 1.1176e+00, -1.1149e+01, 6.0534e+00),
    4: (2000.3, -6.6092e-02, 3.4134e-01, -7.079e-01, 1.6202e+00, -4.0679e+00, 5.7628e+00, -3.2514e+00, 2.6686e-02, 2.0583e-01),
    5: (-0.17433, -5.9684e-03, 3.289e-01, -1.4109e+00, 5.7881e+00, -1.6376e+01, 3.0402e+01, -3.541e+01, 2.3716e+01, -6.9771e+00),
    6: (-13.521, -1.0169e-01, -1.7203e-01, 1.4022e+00, -7.2919e+00, 2.3232e+01, -4.5748e+01, 5.3781e+01, -3.4642e+01, 9.4407e+00),
    7: (246.98, -5.68e-02, -9.7336e-02, 1.1638e-01, -6.4827e-02, -1.2536e-01, 2.8287e-01, -2.5538e-01, 1.1134e-01, -1.7757e-02),
    8: (183.22, 5.2353e-02, -9.3951e-02, 5.1577e-02, -2.7823e-02, 3.807e-02, -4.0417e-02, 2.1154e-02, -5.1971e-03, 4.8589e-04),
    9: (-5.1409, -5.6973e-02, 7.9734e-03, 1.718e-02, -4.1463e-02, 5.2723e-02, -3.072e-02, 9.0107e-03, -1.3122e-03, 7.5765e-05),
    10: (-850.16, -3.7137e-01, 2.7048e-01, -1.6265e-01, 9.2131e-02, -3.702e-02, 9.3433e-03, -1.4137e-03, 1.1769e-04, -4.1547e-06),
    11: (-5.3172, -1.4512e-01, 9.7487e-02, -4.6436e-02, 1.5193e-02, -3.3441e-03, 4.784e-04, -4.2277e-05, 2.0807e-06, -4.3215e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733493B2/embodiment-4")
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
