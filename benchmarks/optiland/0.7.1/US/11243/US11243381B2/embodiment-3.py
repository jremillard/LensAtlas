"""US11243381B2/embodiment-3: miniature camera lens, 6 elements, 3.78 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.78 / 2.4
HALF_FIELD = 39.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.206, None),  # 1: stop
    (1.345, 0.36, (1.5439, 55.95)),
    (1.802, 0.065, None),
    (1.713, 0.267, (1.5439, 55.95)),
    (3.099, 0.184, None),  # 5
    (-9.63, 0.414, (1.5439, 55.95)),
    (-1.568, 0.18, None),
    (-1.201, 0.348, (1.6713, 19.24)),
    (-2.728, 0.355, None),
    (-5.459, 0.623, (1.6713, 19.24)),  # 10
    (-1.853, 0.38, None),
    (-5.999, 0.3, (1.615, 25.92)),
    (1.989, 0.091, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.704, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2371, -8.6398e-02, 1.8301e-02, -3.4657e-01, 2.4497e-01, -1.6681e-01, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -1.7068e-01, 4.7152e-02, -3.1681e-01, 3.4025e-02, -8.8772e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -2.1295e-01, -1.4464e-02, -2.5999e-01, 2.5391e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.2264e-01, 1.1951e-01, -8.322e-01, 1.9814e+00, -1.4523e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.0188e-01, 1.2908e-01, -2.2193e-01, -4.5792e-01, 2.3868e+00, -2.8943e+00, 0.0, 0.0, 0.0),
    7: (0.78487, 2.331e-01, -7.7594e-01, 2.8903e+00, -6.2051e+00, 6.5844e+00, -3.1453e+00, 0.0, 0.0, 0.0),
    8: (0.77133, 5.1024e-01, -1.6472e+00, 4.971e+00, -8.9888e+00, 8.3584e+00, -2.995e+00, 0.0, 0.0, 0.0),
    9: (0.0, 2.5723e-01, -9.0772e-01, 1.3662e+00, -7.9868e-01, -5.6116e-01, 9.9354e-01, -3.513e-01, 0.0, 0.0),
    10: (0.0, 1.1704e-01, -1.8901e-01, -1.4492e+00, 5.834e+00, -1.1366e+01, 1.2889e+01, -8.6048e+00, 3.1097e+00, -4.637e-01),
    11: (0.37403, 1.7435e-01, -1.6959e-01, -3.4047e-01, 1.0347e+00, -1.2653e+00, 8.704e-01, -3.4498e-01, 7.335e-02, -6.455e-03),
    12: (0.0, -2.2135e-01, -1.1739e-01, 2.1615e-01, -1.1779e-01, 3.4913e-02, -5.8691e-03, 5.149e-04, -1.9898e-05, 2.7042e-07),
    13: (-0.8812, -3.678e-01, 2.3338e-01, -1.1325e-01, 3.9795e-02, -9.729e-03, 1.5516e-03, -1.5165e-04, 8.4616e-06, -2.1869e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11243381B2/embodiment-3")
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
