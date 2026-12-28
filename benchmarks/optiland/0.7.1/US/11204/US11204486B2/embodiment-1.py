"""US11204486B2/embodiment-1: miniature camera lens, 6 elements, 3.238 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.238 / 2.15
HALF_FIELD = 44.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (3.759, 0.22, (1.5445, 55.99)),
    (5.288, 0.035, None),
    (3.098, 0.65, (1.5445, 55.99)),
    (-6.663, 0.256, None),  # 5
    (4.743, 0.214, (1.6713, 19.24)),
    (5.139, 0.307, None),
    (-0.834, 0.22, (1.6713, 19.24)),
    (-1.325, 0.03, None),
    (3.96, 0.791, (1.5352, 56.12)),  # 10
    (-4.724, 0.035, None),
    (1.639, 0.747, (1.5352, 56.12)),
    (1.163, 0.903, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.3918, -5.9779e-02, 1.2034e-01, -2.2867e-01, -2.7038e-02, 1.0909e-01, 5.3799e-01, -5.4295e-01),
    3: (17.743, 1.7757e-02, 1.3152e-01, -4.68e-01, -1.3138e-01, 5.3629e-01, 1.3864e+00, -1.0604e+00),
    4: (-7.5912, 5.0571e-02, 3.8548e-02, -3.4948e-01, -2.649e-01, 2.905e-01, 2.0032e+00, -1.4314e+00),
    5: (0.0, -1.8477e-01, -7.9673e-02, 8.0346e-02, 7.2899e-02, -6.9195e-02, -1.0814e-01, 3.2038e-01),
    6: (-7.5225, -1.778e-01, -1.8313e-01, -1.6659e-02, 1.1096e-01, 4.4221e-01, 3.4597e-01, -6.912e-01),
    7: (1.8279, -3.3603e-02, -1.0566e-01, 1.0277e-01, 1.8416e-01, -1.0597e-01, -2.9312e-01, 2.5142e-01),
    8: (-2.3932, 8.8052e-02, 2.028e-01, 1.3355e-01, -1.1253e-01, -2.5491e-01, -6.0691e-02, 1.5038e-01),
    9: (-3.7921, -7.0166e-02, 1.4912e-01, 1.2992e-02, -1.9726e-02, -1.8466e-02, -2.0888e-02, 1.5468e-02),
    10: (0.0, -4.9358e-02, -1.8324e-03, -4.6966e-05, -4.9417e-03, -9.3778e-04, 1.3361e-03, -4.3652e-04),
    11: (0.0, 8.6999e-02, -3.2717e-02, -4.0884e-04, 1.2136e-03, -2.5305e-05, -7.7e-05, 1.1133e-05),
    12: (-8.0807, -7.8077e-02, 1.2681e-02, 3.4595e-05, -8.3525e-05, -7.036e-06, 9.5434e-07, 0.0),
    13: (-4.2204, -4.8542e-02, 8.1739e-03, -1.0526e-03, 6.7481e-05, 1.0003e-06, -9.2468e-08, -1.794e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11204486B2/embodiment-1")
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
