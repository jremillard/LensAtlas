"""US11782236B2/embodiment-1: wide-angle lens, 6 elements, 3.513 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.513 / 1.74
HALF_FIELD = 48.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.111, None),  # 1: stop
    (-17.279, 0.248, (1.5444, 55.82)),
    (50.226, 0.681, None),
    (2.406, 0.565, (1.5444, 55.82)),
    (-20925.533, 0.511, None),  # 5
    (-10.146, 0.496, (1.5444, 55.82)),
    (-3.406, 0.046, None),
    (-9.149, 0.407, (1.661, 20.53)),
    (6.535, 0.144, None),
    (-10.251, 1.313, (1.5444, 55.23)),  # 10
    (-0.936, 0.182, None),
    (15.939, 0.577, (1.5385, 56.11)),
    (0.943, 0.71, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.477, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (88.632, 1.0143e-01, -4.8394e-02, 5.5648e-02, -5.3165e-02, 3.452e-02, -1.4233e-02, 3.5874e-03, -5.0896e-04, 3.087e-05),
    3: (-166.25, 1.0692e-01, 5.7065e-02, -2.4528e-01, 5.1389e-01, -6.4776e-01, 5.1417e-01, -2.492e-01, 6.7586e-02, -7.8919e-03),
    4: (-1.4265, 6.729e-02, -2.4905e-01, 1.0595e+00, -2.7213e+00, 4.4265e+00, -4.5705e+00, 2.8925e+00, -1.0184e+00, 1.5101e-01),
    5: (99.0, 3.1763e-03, -1.8755e-01, 1.0285e+00, -3.2509e+00, 6.2038e+00, -7.3051e+00, 5.1803e+00, -2.0269e+00, 3.3487e-01),
    6: (54.06, -3.1603e-02, 1.6008e-01, -9.3719e-01, 2.335e+00, -3.169e+00, 2.0888e+00, -2.1297e-01, -4.9945e-01, 1.9908e-01),
    7: (3.1889, 7.6102e-02, -4.9868e-01, 4.0311e-01, 6.2529e-02, 2.2556e-01, -1.2071e+00, 1.3909e+00, -6.7898e-01, 1.2549e-01),
    8: (30.666, -1.2814e-01, 3.3772e-01, -2.6598e+00, 6.6785e+00, -8.6944e+00, 6.4774e+00, -2.7508e+00, 6.1532e-01, -5.6168e-02),
    9: (-88.54, -1.0289e-01, 2.7691e-01, -9.0678e-01, 1.4257e+00, -1.3174e+00, 7.6081e-01, -2.6795e-01, 5.2356e-02, -4.3328e-03),
    10: (31.176, -9.0721e-02, 2.614e-01, -5.2954e-01, 4.7007e-01, -1.8902e-01, 2.4444e-02, 5.9691e-03, -2.267e-03, 2.0689e-04),
    11: (-3.2972, -6.4964e-02, -2.7145e-02, 8.7745e-02, -9.7667e-02, 5.9825e-02, -2.0324e-02, 3.8441e-03, -3.8107e-04, 1.5478e-05),
    12: (-40.058, -2.8455e-02, -4.5141e-02, 4.1655e-02, -1.7726e-02, 4.4041e-03, -6.6158e-04, 5.8991e-05, -2.8707e-06, 5.8635e-08),
    13: (-4.4183, -4.7365e-02, 1.3171e-02, -2.1766e-03, 1.1851e-04, 2.1573e-05, -4.9368e-06, 4.3344e-07, -1.8387e-08, 3.0755e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782236B2/embodiment-1")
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
