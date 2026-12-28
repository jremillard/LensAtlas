"""US11314059B2/embodiment-2: miniature camera lens, 7 elements, 4.763 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.763 / 1.55
HALF_FIELD = 39.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392, None),  # 1: stop
    (2.718, 0.645, (1.855, 32.17)),
    (3.6, 0.04, None),
    (2.895, 0.387, (1.9316, 18.9)),
    (2.96, 0.612, None),  # 5
    (23.663, 0.351, (1.6667, 20.53)),
    (6.074, 0.045, None),
    (8.445, 0.659, (1.5462, 55.82)),
    (-29.754, 0.314, None),
    (3.516, 0.427, (1.6407, 23.82)),  # 10
    (2.369, 0.091, None),
    (2.171, 0.438, (1.54618, 55.82)),
    (7.954, 0.236, None),
    (2.575, 0.83, (1.5363, 55.69)),
    (1.839, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.554, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.76412, -5.9288e-03, -3.2688e-03, -2.6464e-04, 9.8802e-04, -7.9338e-04, 1.8301e-04, -1.6952e-05),
    3: (-22.453, -3.5097e-02, 3.2685e-02, -1.8574e-02, 5.9936e-03, -1.4698e-03, 2.6709e-04, -2.1765e-05),
    4: (0.89631, -8.8867e-02, 6.2223e-02, -3.1382e-02, 1.1266e-02, -4.3343e-03, 1.466e-03, -1.8895e-04),
    5: (3.4645, -1.436e-02, -2.2438e-02, 6.1398e-02, -9.7361e-02, 7.6308e-02, -3.1444e-02, 5.2324e-03),
    6: (37.972, -6.5532e-02, 6.7125e-02, -1.5953e-01, 1.7565e-01, -1.158e-01, 3.9593e-02, -4.7173e-03),
    7: (-202.11, -6.1463e-02, 1.0055e-01, -1.9888e-01, 1.8185e-01, -9.9322e-02, 3.1751e-02, -4.2636e-03),
    8: (-97.09, -6.3613e-02, 9.3837e-02, -1.1338e-01, 6.717e-02, -1.884e-02, 2.3713e-03, -8.9658e-05),
    9: (169.36, -6.9521e-02, 3.9313e-02, -3.0475e-02, 1.1131e-02, 5.6944e-04, -1.5632e-03, 3.0407e-04),
    10: (-123.79, -9.4485e-03, -1.2943e-02, 3.9206e-02, -4.2061e-02, 1.8808e-02, -3.9134e-03, 3.1506e-04),
    11: (-39.782, -1.0835e-01, 5.509e-02, 1.5211e-02, -3.2549e-02, 1.4379e-02, -2.6906e-03, 1.8688e-04),
    12: (-9.209, 2.287e-02, -1.0578e-01, 9.0167e-02, -4.129e-02, 9.8076e-03, -1.1592e-03, 5.5246e-05),
    13: (-314.0, 8.0768e-02, -1.2741e-01, 7.5822e-02, -2.5284e-02, 4.7347e-03, -4.5799e-04, 1.7764e-05),
    14: (-31.837, -1.4865e-01, 4.723e-02, -5.0272e-03, -1.8043e-04, 8.708e-05, -7.0366e-06, 1.8285e-07),
    15: (-6.3305, -8.4689e-02, 3.4876e-02, -8.3007e-03, 1.1666e-03, -9.656e-05, 4.4014e-06, -8.6072e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314059B2/embodiment-2")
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
