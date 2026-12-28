"""US11221464B2/embodiment-1: miniature camera lens, 6 elements, 3.605 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.605 / 2.05
HALF_FIELD = 41.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.941, 0.328, (1.5449, 55.93)),
    (2.268, 0.115, None),
    (5.757, 0.439, (1.5449, 55.93)),
    (-2.581, 0.03, None),  # 5
    (2.304, 0.274, (1.6713, 19.24)),
    (1.428, 0.443, None),
    (-18.5, 0.246, (1.651, 21.51)),
    (27.292, 0.214, None),
    (-5.824, 0.578, (1.5449, 55.93)),  # 10
    (-1.23, 0.561, None),
    (-34.87, 0.389, (1.5449, 55.93)),
    (1.577, 0.727, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.8175e-02, -3.1052e-01, 5.0226e-01, -1.1819e-02, -1.9826e+00, 2.9275e+00, -1.3081e+00),
    3: (0.0, -1.0439e-01, -1.4826e-01, 1.6528e-02, -1.0968e-01, 2.8876e-02, 2.346e-01, -1.6494e-01),
    4: (19.288, -2.3928e-02, 4.3012e-02, 5.4627e-03, 3.7155e-02, -1.5788e-02, 4.4699e-03, -1.9079e-02),
    5: (0.0, 3.7498e-02, 1.0927e-01, -1.0595e-02, 1.3364e-01, -3.1734e-02, -1.7031e-01, 7.2855e-02),
    6: (-7.0356, -9.2975e-02, 1.5186e-01, -1.2555e-01, -1.7382e-02, 2.1514e-02, 6.1952e-02, -5.1011e-02),
    7: (-6.2332, 2.6308e-02, -3.406e-03, -1.7164e-02, 5.9059e-03, 0.0, 0.0, 0.0),
    8: (0.0, -1.1243e-01, 4.5202e-02, 3.2986e-02, -1.5871e-02, 0.0, 0.0, 0.0),
    9: (0.0, -1.1588e-01, 3.5928e-02, -1.888e-02, 1.264e-02, -1.2252e-03, -1.2784e-04, 3.259e-04),
    10: (-0.023323, 4.2787e-03, -1.5898e-02, 2.7784e-02, -2.7563e-02, 1.1133e-02, -4.3269e-04, -4.0136e-04),
    11: (-3.3236, -5.8948e-02, 3.1605e-02, 1.3204e-02, -7.677e-03, 9.0254e-04, 1.1012e-04, -4.2294e-05),
    12: (0.0, -1.0074e-01, 3.1657e-02, -5.0659e-03, 4.7077e-04, -3.2969e-06, -2.3039e-06, -3.2885e-08),
    13: (-7.0102, -6.5039e-02, 2.0064e-02, -4.5673e-03, 5.4745e-04, -1.2482e-05, -4.4025e-06, 3.4743e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11221464B2/embodiment-1")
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
