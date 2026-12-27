"""US9110271B2/example-4: miniature camera lens, 7 elements, 6.91 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.91 / 2.4
HALF_FIELD = 40.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (3.909, 0.727, (1.5438, 55.57)),
    (500.0, 0.053, None),
    (4.925, 0.45, (1.6349, 23.97)),
    (3.448, 0.603, None),  # 5
    (-57.008, 1.105, (1.5438, 55.57)),
    (-5.0, 0.317, None),
    (-5.137, 0.6, (1.6349, 23.97)),
    (113.766, 0.173, None),
    (-5.583, 1.255, (1.5346, 56.16)),  # 10
    (-2.301, 0.053, None),
    (6.823, 0.737, (1.6349, 23.97)),
    (6.696, 1.028, None),
    (44.7468, 1.0, (1.5346, 56.16)),
    (3.2663, 0.8, None),  # 15
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.504e-03, -6.007e-04, 5.905e-04, -1.954e-04, 0.0, 0.0, 0.0),
    3: (0.0, 4.631e-03, 1.143e-03, -1.217e-03, 2.229e-05, 0.0, 0.0, 0.0),
    4: (0.0, -1.322e-02, 4.807e-03, -2.279e-03, 1.741e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.172e-02, 4.213e-03, -1.538e-03, 1.088e-04, 0.0, 0.0, 0.0),
    6: (0.0, -8.638e-03, -1.861e-03, -2.196e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -2.794e-03, -2.571e-03, -3.078e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.772e-02, -3.861e-04, -4.941e-04, 3.213e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.741e-02, 1.286e-03, -1.585e-04, 2.416e-05, 0.0, 0.0, 0.0),
    10: (0.0, -1.542e-04, 1.571e-03, -4.206e-05, -4.702e-06, 0.0, 0.0, 0.0),
    11: (-2.803, -1.114e-02, 1.826e-03, 1.158e-04, -1.314e-05, -8.268e-07, 6.918e-08, 0.0),
    12: (0.0, -1.283e-03, -5.2e-04, 2.243e-05, -2.367e-06, 1.112e-07, 0.0, 0.0),
    13: (0.0, -3.696e-03, -2.537e-04, 5.157e-06, -1.905e-07, 2.684e-08, -5.278e-10, 0.0),
    14: (0.0, -1.326e-02, 5.94e-04, 7.406e-06, -9.038e-07, 1.326e-08, 1.455e-10, -3.43e-12),
    15: (-6.299, -8.438e-03, 5.314e-04, -2.122e-05, 4.927e-07, -7.646e-09, 7.431e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110271B2/example-4")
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
