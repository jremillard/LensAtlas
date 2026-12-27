"""US9341823B2/example-2: miniature camera lens, 5 elements, 2.922 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.922 / 2.46
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (0.99, 0.436, (1.544, 55.57)),
    (31.808, 0.046, None),
    (-6.408, 0.21, (1.639, 23.25)),
    (4.855, 0.306, None),  # 5
    (-9.554, 0.25, (1.535, 55.66)),
    (-16.531, 0.252, None),
    (-2.38, 0.295, (1.639, 23.25)),
    (-3.3, 0.08, None),
    (1.17, 0.536, (1.535, 55.66)),  # 10
    (0.962, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.668e-02, 2.535e-01, -1.805e+00, 3.686e+00, -4.291e+00, -4.355e+00, 0.0),
    3: (0.0, -2.078e-02, -2.019e+00, 1.212e+01, -4.162e+01, 6.013e+01, -2.592e+01, 0.0),
    4: (-321.4, 9.129e-02, -1.177e+00, 1.111e+01, -4.126e+01, 6.352e+01, -2.292e+01, 0.0),
    5: (57.22, 2.085e-01, 8.319e-01, -3.094e+00, 1.259e+01, -3.13e+01, 3.811e+01, 0.0),
    6: (0.0, -2.526e-01, 9.716e-02, -1.076e+01, 7.84e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.616e-01, -2.462e+00, 3.4e+00, 5.652e+00, -2.508e+01, 3.183e+01, -1.423e+01),
    8: (-13.87, 1.44e+00, -5.21e+00, 1.058e+01, -1.624e+01, 1.681e+01, -1.028e+01, 2.704e+00),
    9: (4.805, 8.554e-01, -2.044e+00, 2.379e+00, -1.758e+00, 7.895e-01, -1.795e-01, 1.317e-02),
    10: (-3.196, -6.706e-01, 4.49e-01, -1.855e-01, 9.505e-02, -4.493e-02, 1.156e-02, -1.16e-03),
    11: (-4.785, -3.564e-01, 2.815e-01, -1.992e-01, 1.107e-01, -4.082e-02, 8.227e-03, -6.671e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-2")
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
