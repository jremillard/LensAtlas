"""US11221465B2/embodiment-3: miniature camera lens, 6 elements, 3.592 mm, f/2.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.592 / 2.34
HALF_FIELD = 42.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.112, None),  # 1: stop
    (2.095, 0.263, (1.5445, 55.99)),
    (2.684, 0.031, None),
    (1.806, 0.391, (1.5445, 55.99)),
    (4.779, 0.334, None),  # 5
    (-3.278, 0.25, (1.6613, 20.37)),
    (-3.355, 0.172, None),
    (-2.765, 0.388, (1.5352, 56.09)),
    (-2.147, 0.025, None),
    (-3.965, 0.224, (1.6713, 19.24)),  # 10
    (-6.544, 0.499, None),
    (1.532, 0.768, (1.5352, 56.09)),
    (1.216, 0.954, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.4975, -5.7775e-03, -8.3081e-02, 2.9047e-01, -7.1167e-01, -1.1446e+00, 5.264e+00, -4.5394e+00),
    3: (8.7126, 3.6897e-01, -7.1121e-01, -1.9432e-01, 1.6342e+00, -1.4566e+00, 1.2315e+00, -3.2786e+00),
    4: (2.7672, 3.4133e-01, -8.0389e-01, 1.707e-01, 1.3506e+00, -1.2488e+00, -1.0692e+00, -1.5448e-01),
    5: (38.566, -8.6553e-02, -9.3136e-02, 4.5921e-02, -5.0939e-01, -4.9321e-01, 4.4633e+00, -5.4055e+00),
    6: (6.3659, -1.4956e-01, -1.3693e-03, 1.3171e-01, 2.6483e-01, -8.5037e-01, 4.0829e+00, -3.3702e+00),
    7: (0.70392, -9.3489e-03, -8.9269e-02, 1.2555e-01, 2.583e-01, -4.6423e-02, 3.8659e-01, -3.9287e-01),
    8: (-33.737, -7.8962e-02, 9.2717e-02, -1.7522e-02, -5.3526e-02, 1.0438e-02, 1.3067e-01, -9.8811e-02),
    9: (1.4102, -5.0911e-02, 8.4817e-02, 6.7177e-03, -5.7337e-03, 1.8916e-03, -5.2497e-04, -1.3945e-03),
    10: (-48.239, -4.3016e-02, -1.2191e-02, 2.8998e-03, 1.0193e-03, -2.3705e-03, 6.4879e-04, 5.5124e-04),
    11: (-18.571, 1.4764e-02, -2.232e-02, -4.1047e-04, 7.6731e-04, 3.9673e-04, 1.2459e-04, -7.9092e-05),
    12: (-6.6203, -8.0995e-02, 1.0935e-02, 1.7661e-04, -3.6496e-05, -5.3093e-06, -1.4926e-06, 2.1758e-07),
    13: (-3.9965, -4.7392e-02, 7.8946e-03, -1.0882e-03, 5.8116e-05, 5.4401e-07, -4.3385e-08, 6.9235e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11221465B2/embodiment-3")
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
