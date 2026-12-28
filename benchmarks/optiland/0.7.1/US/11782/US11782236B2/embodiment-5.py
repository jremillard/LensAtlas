"""US11782236B2/embodiment-5: wide-angle lens, 6 elements, 3.51 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 1.74
HALF_FIELD = 48.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.103, None),  # 1: stop
    (-19.685, 0.247, (1.5444, 55.82)),
    (733.848, 0.674, None),
    (2.531, 0.543, (1.5444, 55.82)),
    (3406.508, 0.487, None),  # 5
    (-8.578, 0.507, (1.5444, 55.82)),
    (-3.423, 0.034, None),
    (-8.66, 0.406, (1.661, 20.53)),
    (6.561, 0.132, None),
    (-13.458, 1.351, (1.5444, 55.23)),  # 10
    (-0.814, 0.098, None),
    (23.766, 0.554, (1.5385, 56.11)),
    (0.816, 0.76, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.536, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (93.128, 1.0005e-01, -4.7676e-02, 5.6032e-02, -5.3284e-02, 3.4497e-02, -1.4233e-02, 3.591e-03, -5.1146e-04, 3.1023e-05),
    3: (-34.281, 1.0667e-01, 5.6082e-02, -2.447e-01, 5.1399e-01, -6.4813e-01, 5.1384e-01, -2.4852e-01, 6.7167e-02, -7.8121e-03),
    4: (-1.512, 6.5424e-02, -2.455e-01, 1.0575e+00, -2.7183e+00, 4.4251e+00, -4.5703e+00, 2.8925e+00, -1.0183e+00, 1.5119e-01),
    5: (-98.951, 3.4465e-03, -1.8553e-01, 1.0296e+00, -3.2507e+00, 6.2038e+00, -7.305e+00, 5.1807e+00, -2.0266e+00, 3.3454e-01),
    6: (49.915, -2.1281e-02, 1.5651e-01, -9.3109e-01, 2.3396e+00, -3.1738e+00, 2.0883e+00, -2.0881e-01, -4.969e-01, 1.9584e-01),
    7: (3.693, 6.8675e-02, -4.931e-01, 3.9661e-01, 6.8028e-02, 2.2629e-01, -1.2085e+00, 1.3908e+00, -6.785e-01, 1.2535e-01),
    8: (28.985, -1.2781e-01, 3.3895e-01, -2.6593e+00, 6.6779e+00, -8.6949e+00, 6.4781e+00, -2.7504e+00, 6.1488e-01, -5.5994e-02),
    9: (-93.959, -1.0109e-01, 2.7689e-01, -9.0668e-01, 1.4258e+00, -1.3174e+00, 7.6081e-01, -2.6796e-01, 5.2361e-02, -4.3344e-03),
    10: (39.636, -9.4292e-02, 2.6146e-01, -5.2962e-01, 4.6998e-01, -1.8904e-01, 2.4449e-02, 5.9724e-03, -2.266e-03, 2.0604e-04),
    11: (-3.4433, -6.6012e-02, -2.7055e-02, 8.7652e-02, -9.7677e-02, 5.9827e-02, -2.0324e-02, 3.8442e-03, -3.8108e-04, 1.5476e-05),
    12: (-40.61, -2.7624e-02, -4.5355e-02, 4.1646e-02, -1.7726e-02, 4.4041e-03, -6.6158e-04, 5.899e-05, -2.8708e-06, 5.8632e-08),
    13: (-4.9299, -4.7451e-02, 1.3148e-02, -2.1748e-03, 1.1847e-04, 2.1551e-05, -4.9383e-06, 4.3336e-07, -1.8395e-08, 3.0611e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782236B2/embodiment-5")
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
