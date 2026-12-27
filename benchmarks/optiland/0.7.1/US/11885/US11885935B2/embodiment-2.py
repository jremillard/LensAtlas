"""US11885935B2/embodiment-2: miniature camera lens, 8 elements, 6.064 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.064 / 2.4
HALF_FIELD = 22.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.553, None),  # 1: stop
    (1.687, 0.755, (1.5444, 55.82)),
    (9.22, 0.053, None),
    (6.769, 0.27, (1.5444, 55.82)),
    (15.6, 0.091, None),  # 5
    (15.376, 0.22, (1.64, 23.54)),
    (2.732, 0.419, None),
    (15.526, 0.414, (1.5444, 55.82)),
    (22.286, 0.534, None),
    (-12.889, 0.382, (1.64, 23.54)),  # 10
    (-8.742, 0.056, None),
    (-11.755, 0.479, (1.64, 23.54)),
    (-9.889, 0.746, None),
    (-19.107, 0.25, (1.5444, 55.82)),
    (3.746, 0.193, None),  # 15
    (-31.02, 0.5, (1.64, 23.54)),
    (-24.507, 0.305, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10706, 4.8117e-03, -2.5767e-03, 1.0734e-02, -1.0779e-02, 5.2883e-03, 8.6287e-05, -5.562e-04),
    3: (-5.8343, -7.5977e-03, -4.5175e-03, -4.91e-04, -2.6041e-05, 6.4526e-05, 1.2765e-04, 1.3807e-04),
    4: (-15.284, -8.6599e-03, -6.3945e-03, -3.8615e-03, 8.4698e-04, 1.9105e-03, 1.0869e-03, 1.5019e-04),
    5: (-887.8, -3.2752e-02, 1.1249e-02, 2.1076e-01, -3.4456e-01, 2.2821e-01, -6.1986e-02, 7.6556e-03),
    6: (-1000.0, -1.0669e-01, 2.0148e-01, 1.4538e-01, -5.5032e-01, 4.764e-01, -1.6754e-01, 1.8777e-02),
    7: (-1.7293, -6.7132e-02, 2.9634e-01, -9.1009e-02, -1.2324e-01, 9.903e-02, 4.085e-03, -1.4362e-02),
    8: (-78.488, -2.5625e-02, 7.9031e-02, 1.3176e-01, -2.283e-01, 1.5162e-01, -4.2792e-02, 1.3913e-03),
    9: (0.43234, -3.4369e-02, 5.9894e-02, 6.82e-02, -1.3524e-01, 8.8231e-02, -1.6498e-02, -5.4375e-03),
    10: (-69.707, -5.1379e-02, 6.978e-03, -1.647e-02, 5.4213e-04, -2.2334e-03, -4.6769e-03, 2.7969e-03),
    11: (17.462, -3.764e-03, -1.5487e-02, 1.1938e-03, -3.5307e-03, -3.691e-04, 7.3425e-04, 5.1557e-04),
    12: (57.953, -2.4857e-02, 5.1963e-03, -2.6148e-04, 2.3815e-03, 5.7801e-04, 1.1544e-04, -1.7682e-04),
    13: (29.214, -4.2863e-02, 8.7266e-03, 3.6028e-03, -5.2634e-04, 7.4783e-05, 3.4424e-05, -3.2579e-05),
    14: (-479.96, -1.6282e-01, -2.8542e-02, 7.5687e-02, -3.4952e-02, 3.0865e-03, 1.5875e-03, -2.8709e-04),
    15: (0.51822, -1.7536e-01, 3.0229e-02, 3.1747e-02, -2.7239e-02, 8.8658e-03, -1.3796e-03, 8.7449e-05),
    16: (124.01, -9.8218e-02, 9.4986e-02, -4.9341e-02, 1.3964e-02, -2.3246e-03, 2.2488e-04, -9.7197e-06),
    17: (43.724, -8.7765e-02, 7.0336e-02, -3.171e-02, 8.0434e-03, -1.1787e-03, 9.0999e-05, -2.592e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11885935B2/embodiment-2")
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
