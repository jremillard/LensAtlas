"""US11966016B2/embodiment-2: wide-angle lens, 6 elements, 1.722 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.722 / 2.4
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.839, None),  # 1: stop
    (-6.432, 0.246, (1.5444, 55.82)),
    (4.475, 0.593, None),
    (2.627, 0.664, (1.5444, 55.82)),
    (-1.078, 0.02, None),  # 5
    (3.425, 0.21, (1.64, 23.54)),
    (1.7, 0.223, None),
    (-2.803, 0.553, (1.5444, 55.82)),
    (-1.866, 0.108, None),
    (-45.641, 0.392, (1.5444, 55.82)),  # 10
    (-1.067, 0.096, None),
    (1.984, 0.316, (1.64, 23.54)),
    (0.588, 0.321, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (34.15, 6.3122e-01, -8.1873e-01, 1.2345e+00, -1.5169e+00, 1.403e+00, -9.202e-01, 2.8243e-01),
    3: (-4.6591, 8.8241e-01, -8.014e-01, 2.8162e+00, -1.0153e+01, 3.3252e+01, -5.5649e+01, 3.1903e+01),
    4: (-10.076, 3.7202e-02, 3.7248e-01, -1.3811e+01, 1.368e+02, -8.2443e+02, 2.5614e+03, -3.3127e+03),
    5: (-11.188, -1.4205e+00, 5.0214e+00, -1.7872e+01, 3.6888e+01, -4.6818e+01, 3.2895e+01, -1.8035e+01),
    6: (20.502, -7.3125e-01, 3.6169e-01, -1.1123e-01, -3.7161e+00, -2.0422e+00, 2.5e+01, -2.3168e+01),
    7: (-13.818, 1.1795e-01, -1.8411e+00, 7.7172e+00, -1.9692e+01, 2.936e+01, -2.3942e+01, 8.6414e+00),
    8: (6.4926, 4.4151e-01, -7.6278e-01, 5.3441e-01, 3.7375e+00, -1.0439e+01, 1.064e+01, -3.9838e+00),
    9: (-3.0933, 7.2653e-01, -4.3339e+00, 1.0636e+01, -1.623e+01, 1.5743e+01, -8.3752e+00, 1.7884e+00),
    10: (89.656, 1.2574e+00, -4.4106e+00, 8.4106e+00, -1.1739e+01, 1.0903e+01, -5.8067e+00, 1.3071e+00),
    11: (-2.529, 1.4979e+00, -3.6763e+00, 4.7635e+00, -3.8726e+00, 2.0301e+00, -6.6332e-01, 1.0362e-01),
    12: (-1.4628, -2.3656e-01, -1.9985e+00, 4.3379e+00, -4.2589e+00, 2.1616e+00, -5.1649e-01, 4.0372e-02),
    13: (-3.127, -5.4761e-01, 6.0126e-01, -4.1248e-01, 1.79e-01, -4.8055e-02, 7.1622e-03, -4.4393e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966016B2/embodiment-2")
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
