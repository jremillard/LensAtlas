"""US11215799B2/embodiment-1: miniature camera lens, 6 elements, 3.843 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.843 / 2.03
HALF_FIELD = 40.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.741, 0.24, (1.5449, 55.93)),
    (1.882, 0.09, None),
    (2.649, 0.667, (1.5449, 55.93)),
    (-4.175, 0.038, None),  # 5
    (4.54, 0.22, (1.6713, 19.24)),
    (1.937, 0.533, None),
    (10.092, 0.315, (1.651, 21.51)),
    (6.435, 0.389, None),
    (8.439, 0.605, (1.5449, 55.93)),  # 10
    (-1.204, 0.224, None),
    (-2.686, 0.517, (1.5449, 55.93)),
    (1.542, 0.744, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.822, -1.0039e-02, -3.4035e-02, -4.7791e-03, -2.262e-02, -1.3511e-02, 3.9352e-02, -1.5339e-02),
    3: (-1.9976, -1.2447e-02, -2.4555e-02, -4.3052e-02, -2.1831e-03, 1.5023e-02, 2.6848e-03, -1.1167e-03),
    4: (-0.041466, 8.7797e-03, 7.2027e-04, -5.4587e-03, 1.7306e-03, 7.6087e-04, 1.7553e-03, -2.399e-03),
    5: (-62.787, -3.5908e-02, -1.745e-02, 2.914e-02, 5.8534e-04, -8.5653e-03, -6.0987e-03, 2.9519e-03),
    6: (0.0, -6.432e-02, 1.8281e-03, 1.0304e-02, -4.8498e-03, 3.9937e-04, 4.9437e-03, -2.4708e-03),
    7: (-9.8725, 2.5582e-02, 2.5311e-03, -6.4087e-03, 2.0955e-03, 7.8785e-03, -3.9394e-03, 2.4792e-03),
    8: (0.0, -1.4656e-01, 4.5676e-02, 2.0775e-03, -1.5091e-02, -3.3065e-04, 5.5056e-03, -2.6816e-03),
    9: (0.0, -1.8528e-01, 5.3834e-02, -1.1061e-02, -1.3615e-03, 1.1003e-03, 2.5499e-04, -3.8358e-05),
    10: (0.0, -7.7285e-02, -3.943e-03, 3.1369e-03, 2.785e-04, 6.7234e-05, 2.2981e-05, -1.1803e-05),
    11: (-4.2051, -2.8933e-02, 1.5555e-02, -2.7325e-04, -2.9499e-04, -4.0836e-05, -4.0611e-07, 3.0677e-06),
    12: (0.0, 1.2957e-02, 3.4954e-03, 1.2295e-04, -3.0339e-05, -7.2393e-06, -6.7068e-07, 2.4826e-07),
    13: (-9.8797, -2.836e-02, 4.7581e-03, -6.1285e-04, 1.7285e-05, 2.5376e-06, -6.1674e-08, -1.474e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215799B2/embodiment-1")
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
