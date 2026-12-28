"""US11525983B2/embodiment-2: miniature camera lens, 5 elements, 5.447 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.447 / 2.4
HALF_FIELD = 22.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.505, None),  # 1: stop
    (1.434, 0.888, (1.5444, 55.82)),
    (-5.468, 0.147, None),
    (206.05, 0.23, (1.6355, 23.97)),
    (1.745, 0.277, None),  # 5
    (10.442, 0.243, (1.5444, 55.82)),
    (7.657, 1.263, None),
    (-4.161, 0.541, (1.6713, 19.24)),
    (-3.237, 0.168, None),
    (-1.984, 0.27, (1.5444, 55.82)),  # 10
    (-4.63, 0.2, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.11372, -2.36e-03, 2.4607e-02, -1.3939e-01, 4.0011e-01, -6.9444e-01, 7.3607e-01, -4.7577e-01, 1.7311e-01, -2.788e-02),
    3: (-86.488, 2.1782e-02, 3.1482e-02, -1.3816e-01, 1.7554e-01, 6.9278e-02, -5.6981e-01, 7.9121e-01, -4.8717e-01, 1.1557e-01),
    4: (99.0, -3.576e-02, 2.6694e-01, -5.1686e-01, 6.5367e-01, -1.8574e-01, -9.3107e-01, 1.5975e+00, -1.0646e+00, 2.5942e-01),
    5: (2.6155, -1.9672e-01, 5.4204e-01, -1.1644e+00, 4.629e+00, -1.5137e+01, 3.3724e+01, -4.5835e+01, 3.3822e+01, -1.0358e+01),
    6: (99.9, 8.497e-02, 2.5435e-01, 4.2313e-01, -3.244e+00, 1.2047e+01, -2.6738e+01, 3.5187e+01, -2.5121e+01, 7.4229e+00),
    7: (77.712, 1.6461e-01, 2.484e-01, -3.7799e-01, 3.6789e-01, 2.2782e+00, -1.152e+01, 2.3333e+01, -2.2537e+01, 8.4837e+00),
    8: (-7.9551, -1.0175e-01, 1.473e-01, -4.7073e-01, 9.0044e-01, -1.303e+00, 1.351e+00, -9.0356e-01, 3.3714e-01, -5.201e-02),
    9: (2.0897, -1.7714e-01, 2.8407e-01, -3.7761e-01, 3.8027e-01, -3.1612e-01, 1.9098e-01, -7.289e-02, 1.4867e-02, -1.12e-03),
    10: (-0.81108, -3.3123e-01, 5.7043e-01, -4.6916e-01, 2.762e-01, -1.722e-01, 9.9318e-02, -3.697e-02, 7.321e-03, -5.9e-04),
    11: (1.6458, -1.7515e-01, 2.3847e-01, -1.7277e-01, 8.7314e-02, -3.783e-02, 1.3293e-02, -3.15e-03, 4.17e-04, -2.2861e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11525983B2/embodiment-2")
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
