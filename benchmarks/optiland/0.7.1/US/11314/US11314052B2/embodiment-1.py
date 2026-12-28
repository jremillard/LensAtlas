"""US11314052B2/embodiment-1: miniature camera lens, 6 elements, 3.837 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.837 / 2.02
HALF_FIELD = 40.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (7.582, 0.217, (1.5449, 55.93)),
    (9.279, 0.03, None),
    (1.568, 0.575, (1.5449, 55.93)),
    (31.329, 0.04, None),  # 5
    (20.761, 0.22, (1.651, 21.51)),
    (3.343, 0.385, None),
    (6.269, 0.27, (1.651, 21.51)),
    (6.642, 0.422, None),
    (-5.195, 0.587, (1.5449, 55.93)),  # 10
    (-1.023, 0.299, None),
    (-2.67, 0.375, (1.5449, 55.93)),
    (1.64, 0.871, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.8327e-02, 3.4754e-02, -4.8515e-03, 4.1934e-03, -3.0006e-04, 1.7133e-03, -1.515e-03),
    3: (0.0, -2.0102e-02, 2.3697e-02, 3.6574e-02, -1.708e-02, 1.6353e-03, -4.5547e-04, 2.756e-03),
    4: (-0.36099, 2.7353e-02, -2.7433e-02, 3.4515e-02, -2.8796e-02, -2.4427e-02, 3.2537e-02, -6.1599e-02),
    5: (0.0, -1.0656e-01, 1.2514e-01, -1.9155e-01, 2.1389e-02, 5.5079e-02, -2.4917e-03, -2.6601e-02),
    6: (-50.0, -6.1413e-02, 2.162e-01, -2.0025e-01, -2.4456e-02, 6.0831e-02, 1.3166e-01, -6.9649e-02),
    7: (-0.086971, 3.7397e-02, 9.0204e-02, 5.5882e-02, -7.1365e-02, -1.7375e-01, 2.9323e-01, -1.0599e-02),
    8: (0.0, -1.2711e-01, 1.0136e-02, 2.4797e-02, -2.2659e-02, 1.1796e-02, 1.9216e-02, -3.3676e-02),
    9: (0.0, -1.1096e-01, 2.8383e-02, -2.8704e-02, 2.7209e-02, 2.6689e-03, -2.2497e-04, -2.7871e-03),
    10: (5.6225, -8.6763e-03, -2.8879e-02, 3.972e-02, -4.553e-02, 1.75e-02, -8.6878e-04, -2.9193e-04),
    11: (-4.0096, -4.9975e-02, 2.6484e-02, 1.3589e-02, -1.2169e-02, 1.807e-03, 3.031e-04, -8.4818e-05),
    12: (-29.394, -1.0105e-01, 4.1306e-02, -7.5398e-03, 6.8221e-04, -6.423e-06, -3.3028e-06, 1.4445e-07),
    13: (-12.354, -6.7418e-02, 2.2905e-02, -6.2298e-03, 8.2654e-04, -2.2681e-05, -7.9642e-06, 8.0397e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314052B2/embodiment-1")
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
