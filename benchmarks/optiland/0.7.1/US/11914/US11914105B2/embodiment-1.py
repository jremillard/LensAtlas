"""US11914105B2/embodiment-1: miniature camera lens, 5 elements, 2.75 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.75 / 2.02
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.117, None),  # 1: stop
    (1.392, 0.521, (1.545, 55.81)),
    (5.048, 0.254, None),
    (3.033, 0.235, (1.661, 20.53)),
    (2.434, 0.187, None),  # 5
    (-2.729, 0.229, (1.661, 20.53)),
    (-6.0, 0.026, None),
    (31.755, 0.707, (1.545, 55.81)),
    (-0.883, 0.141, None),
    (2.412, 0.332, (1.545, 55.81)),  # 10
    (0.653, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.1822, -5.8364e-02, -1.3104e+00, 2.0212e+01, -1.6787e+02, 7.9881e+02, -2.2906e+03, 3.907e+03, -3.6544e+03, 1.4434e+03),
    3: (-23.972, -1.5904e-01, 2.0922e-01, -2.5307e+00, 7.7218e+00, -4.426e+00, -4.1828e+01, 1.2662e+02, -1.4681e+02, 6.2979e+01),
    4: (-34.54, -8.59e-02, -2.1394e+00, 1.3833e+01, -7.4214e+01, 2.4931e+02, -5.112e+02, 6.3884e+02, -4.4692e+02, 1.3349e+02),
    5: (-68.311, 5.2801e-01, -3.6889e+00, 1.4918e+01, -4.7028e+01, 9.938e+01, -1.1614e+02, 4.9595e+01, 2.4278e+01, -2.2153e+01),
    6: (3.6985, 1.3667e-01, 4.7847e-01, -8.3367e+00, 5.0734e+01, -1.5977e+02, 2.9967e+02, -3.3937e+02, 2.132e+02, -5.6614e+01),
    7: (6.9834, 5.5977e-01, -3.3884e+00, 6.8955e+00, -1.0867e+00, -1.6089e+01, 2.8468e+01, -2.4021e+01, 1.0879e+01, -2.1508e+00),
    8: (47.202, 6.7025e-01, -3.4995e+00, 7.1386e+00, -5.0358e+00, -5.5006e+00, 1.5293e+01, -1.4504e+01, 6.7387e+00, -1.2869e+00),
    9: (-0.96414, 3.8244e-01, 2.9295e-02, -1.8926e+00, 5.055e+00, -7.3599e+00, 6.7501e+00, -3.768e+00, 1.1484e+00, -1.4553e-01),
    10: (-86.883, -3.0915e-01, 9.8576e-02, -8.6131e-02, 2.1189e-01, -1.9013e-01, 8.8674e-02, -2.3928e-02, 3.5903e-03, -2.3332e-04),
    11: (-4.8621, -2.7439e-01, 2.6161e-01, -2.1593e-01, 1.3999e-01, -6.8741e-02, 2.4275e-02, -5.7143e-03, 7.885e-04, -4.7436e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914105B2/embodiment-1")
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
