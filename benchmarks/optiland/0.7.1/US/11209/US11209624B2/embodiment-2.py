"""US11209624B2/embodiment-2: miniature camera lens, 6 elements, 3.848 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.848 / 2.03
HALF_FIELD = 40.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (1.742, 0.244, (1.5449, 55.93)),
    (1.995, 0.082, None),
    (2.987, 0.667, (1.5449, 55.93)),
    (-4.068, 0.024, None),  # 5
    (3.213, 0.22, (1.6713, 19.24)),
    (1.672, 0.484, None),
    (22.376, 0.319, (1.651, 21.51)),
    (8.643, 0.313, None),
    (-10.444, 0.6, (1.5449, 55.93)),  # 10
    (-1.249, 0.43, None),
    (-7.323, 0.464, (1.5449, 55.93)),
    (1.597, 0.738, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0894, -9.4209e-03, -4.0264e-02, -3.8043e-03, -1.991e-02, -1.5071e-02, 2.4569e-02, -4.8522e-03),
    3: (-1.4504, -7.466e-03, -2.9043e-02, -3.6519e-02, -1.3016e-02, 1.2111e-02, 1.4408e-02, -5.2983e-03),
    4: (-0.62105, 6.2714e-03, 8.6324e-03, -1.319e-02, 4.8961e-03, 7.3244e-03, 2.1422e-03, -4.2966e-03),
    5: (-70.099, -5.4288e-02, 1.1648e-03, 1.868e-02, -9.8224e-04, -3.411e-03, -4.6186e-03, 1.1999e-03),
    6: (0.0, -7.8277e-02, 4.356e-03, 4.6269e-03, -6.5904e-03, 6.4047e-04, 6.99e-03, -4.2521e-03),
    7: (-8.1072, 4.561e-02, -8.2917e-03, -1.9738e-02, 1.7045e-02, 1.05e-02, -1.3271e-02, 4.7825e-03),
    8: (0.0, -1.4537e-01, 6.9852e-02, 1.0292e-02, -1.9925e-02, -2.3489e-04, 1.0671e-02, -5.4422e-03),
    9: (0.0, -1.7465e-01, 6.7909e-02, -1.4547e-02, 1.0604e-03, 2.6144e-03, 5.8074e-04, -8.8816e-04),
    10: (0.0, -7.0912e-02, -6.6271e-03, 4.1406e-03, -2.2397e-04, -1.0828e-04, 1.0421e-06, -8.3671e-05),
    11: (-3.3728, -3.9794e-02, 1.3552e-02, -9.1475e-04, -4.0679e-04, -2.3562e-05, 7.5587e-06, 6.1413e-06),
    12: (0.0, -1.9403e-02, 2.8276e-03, 2.0795e-04, -2.9593e-06, -3.5546e-06, -7.4413e-07, 9.96e-08),
    13: (-7.9911, -3.0832e-02, 5.2519e-03, -6.4644e-04, 1.7837e-05, 1.7915e-06, -8.7804e-08, -2.2497e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209624B2/embodiment-2")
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
