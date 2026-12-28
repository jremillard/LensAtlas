"""US10830995B2/embodiment-2: miniature camera lens, 6 elements, 3.783 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.783 / 2.1
HALF_FIELD = 38.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.8642, 0.23, (1.6713, 19.24)),
    (1.316, 0.028, None),
    (1.3822, 0.594, (1.5445, 55.99)),
    (-77.1378, 0.541, None),  # 5
    (-6.415, 0.473, (1.8081, 22.76)),
    (41.5749, 0.184, None),
    (-2.5848, 0.528, (1.5449, 55.93)),
    (-1.7191, 0.03, None),
    (3.1853, 0.54, (1.5352, 56.09)),  # 10
    (-9.4498, 0.759, None),
    (-2.0434, 0.23, (1.5352, 56.09)),
    (4.1279, 0.137, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6522, -4.3758e-02, -1.5584e-02, 1.4601e-02, -1.1954e-01, 2.2785e-01, -2.1959e-01, 8.1579e-02),
    3: (-3.7346, -8.5391e-03, 2.0807e-02, -2.4104e-01, 3.7703e-01, -3.6534e-01, 1.7706e-01, -2.7503e-02),
    4: (-4.8823, 8.7491e-02, 5.6403e-03, -1.1406e-01, 1.7755e-01, -7.5041e-02, -2.0236e-02, 1.7566e-02),
    5: (92.276, -3.6802e-02, -4.7414e-03, 1.101e-01, -2.0138e-01, 3.1396e-01, -2.4757e-01, 6.6731e-02),
    6: (29.546, -1.6979e-01, -1.0111e-02, 7.6727e-02, -3.6904e-02, -2.0017e-02, 3.7276e-02, -2.1838e-02),
    7: (96.698, -1.271e-01, 1.467e-02, 1.8517e-02, 2.6187e-03, 3.5918e-04, -5.0209e-03, 1.5296e-03),
    8: (2.5573, 9.8787e-02, -5.8546e-02, 1.7426e-02, 8.8417e-03, -1.8295e-03, -3.4247e-03, 1.4806e-03),
    9: (-3.7986, -6.197e-02, 2.4645e-02, -6.5373e-03, -2.7831e-03, -6.1168e-04, 2.0936e-04, 3.3496e-04),
    10: (1.7506, -5.0245e-02, 1.7237e-03, -2.1648e-03, -5.9065e-04, 8.9061e-05, 7.4396e-05, -1.376e-05),
    11: (18.558, 1.201e-02, -9.4258e-03, 3.0914e-04, 2.3924e-04, 4.1963e-05, 5.6658e-06, -9.6191e-07),
    12: (-0.83743, -4.7101e-02, 1.0018e-02, 1.4719e-03, -5.2587e-05, -2.8104e-05, -3.5865e-06, 8.7178e-07),
    13: (-6.9005, -6.0301e-02, 1.5231e-02, -1.7957e-03, -1.4479e-06, 1.155e-05, 7.8236e-07, -1.5891e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830995B2/embodiment-2")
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
