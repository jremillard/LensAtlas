"""US11314054B2/embodiment-2: miniature camera lens, 6 elements, 3.803 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2
HALF_FIELD = 40.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.214, 0.485, (1.5449, 55.93)),
    (-13.637, 0.087, None),
    (-15.459, 0.402, (1.5449, 55.93)),
    (-12.504, 0.062, None),  # 5
    (3.432, 0.22, (1.6713, 19.24)),
    (2.035, 0.378, None),
    (25.527, 0.297, (1.651, 21.51)),
    (8.032, 0.285, None),
    (-9.083, 0.684, (1.5449, 55.93)),  # 10
    (-1.176, 0.512, None),
    (-8.216, 0.393, (1.5449, 55.93)),
    (1.522, 0.734, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11651, -4.0884e-02, -1.0906e-01, 7.8533e-02, 1.1281e-01, -5.9359e-01, 6.8968e-01, -2.5963e-01),
    3: (0.0, -7.8437e-02, 8.008e-03, -2.8516e-02, 3.1551e-02, -1.6867e-02, 0.0, 0.0),
    4: (0.0, 6.0865e-02, 4.8463e-02, 5.4834e-03, 1.3049e-02, 3.7536e-04, -2.6851e-02, 1.3239e-02),
    5: (0.0, 5.1788e-02, -4.6861e-02, 2.3889e-02, 3.4178e-04, 2.4857e-03, 0.0, 0.0),
    6: (0.0, -1.5427e-01, 2.8764e-03, 7.4421e-03, 6.6442e-03, 7.1251e-03, 2.2255e-02, -1.6291e-02),
    7: (-8.8566, -1.1375e-02, -1.9394e-02, 4.4156e-02, -7.9812e-03, -4.3736e-03, 6.6502e-03, 4.3227e-04),
    8: (0.0, -1.5577e-01, 7.5159e-02, 3.1224e-03, -2.2246e-02, -6.891e-03, 1.757e-02, -8.0198e-03),
    9: (0.0, -1.7059e-01, 4.7367e-02, 6.7051e-04, -4.3871e-03, -2.5869e-03, 1.5223e-03, 2.5194e-04),
    10: (-73.215, -5.7791e-02, -3.736e-02, 1.8748e-02, 3.2024e-04, -3.7995e-03, -1.3587e-04, 6.4732e-04),
    11: (-3.4031, -6.2626e-02, 1.8878e-02, -2.8015e-03, -1.3422e-03, 5.8498e-04, 3.7647e-04, -1.3369e-04),
    12: (0.0, -3.3529e-02, 8.2469e-03, -6.6371e-04, 3.045e-05, -1.2325e-06, -9.0734e-08, 1.2503e-08),
    13: (-7.9862, -3.2428e-02, 5.8866e-03, -7.9325e-04, 3.6516e-05, -6.4174e-08, -6.705e-08, 1.0414e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314054B2/embodiment-2")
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
