"""US10712536B2/embodiment-1: miniature camera lens, 6 elements, 4.124 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.124 / 2.2
HALF_FIELD = 43.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.1, 0.423, (1.5352, 56.09)),
    (12.512, 0.031, None),
    (4.238, 0.25, (1.8052, 25.43)),
    (3.396, 0.344, None),  # 5
    (-4.285, 0.222, (1.9229, 18.9)),
    (-10.221, 0.104, None),
    (6.104, 0.511, (1.5352, 56.09)),
    (-14.118, 0.692, None),
    (11.991, 0.659, (1.5352, 56.09)),  # 10
    (-2.137, 0.867, None),
    (-1.482, 0.233, (1.5352, 56.09)),
    (6.715, 0.155, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.062427, 1.1791e-02, 1.1309e-02, -1.3361e-02, 1.5186e-02, -1.7237e-03, 1.501e-03, 1.7698e-03),
    3: (-99.478, 8.5965e-03, -3.4961e-03, 2.3826e-02, 7.8491e-03, -9.7429e-04, 2.2761e-03, 6.8706e-03),
    4: (-14.738, -2.2257e-02, -9.889e-03, 1.6051e-02, 1.4508e-02, 4.0853e-03, 1.4362e-05, -3.4957e-03),
    5: (-0.72082, -6.199e-02, -1.3006e-02, -5.0299e-03, 3.0238e-03, 8.5471e-03, 5.173e-03, -5.7345e-03),
    6: (11.196, -2.4525e-02, 5.374e-04, -1.5033e-02, 1.8624e-03, -1.7267e-03, -3.3065e-03, 9.1632e-03),
    7: (52.157, -4.0428e-02, 4.0688e-02, 1.5461e-02, -1.8658e-02, 1.5531e-03, -3.3654e-03, 2.9559e-03),
    8: (-16.783, -1.0537e-01, 5.343e-02, -1.5944e-03, -2.3846e-03, -1.903e-04, -2.2566e-04, 3.1768e-04),
    9: (22.201, -7.2818e-02, -6.1107e-03, -5.0262e-04, 3.6301e-03, -2.4459e-04, 1.8609e-04, 3.4642e-04),
    10: (5.5729, -2.4288e-02, 3.415e-03, -3.7283e-03, 3.5578e-04, -5.4134e-06, -5.1194e-06, 2.8067e-06),
    11: (-0.338, 3.0745e-02, 4.8577e-03, -1.8482e-03, 2.7494e-04, -9.6241e-07, -4.2113e-07, -2.4619e-07),
    12: (-2.7893, -4.0164e-02, 8.0597e-03, 1.663e-04, -6.5713e-05, -6.9238e-06, 1.1989e-06, -3.7406e-08),
    13: (3.5434, -2.7984e-02, 2.9463e-03, -2.8211e-04, 6.7804e-06, -3.9324e-06, 7.7932e-07, -4.3258e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712536B2/embodiment-1")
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
