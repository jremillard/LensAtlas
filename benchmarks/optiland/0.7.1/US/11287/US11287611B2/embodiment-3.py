"""US11287611B2/embodiment-3: miniature camera lens, 6 elements, 3.386 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.386 / 2.6
HALF_FIELD = 43.785

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (3.284, 0.257, (1.5445, 55.99)),
    (3.891, 0.2, None),
    (-6.327, 1.149, (1.5445, 55.99)),
    (-6.956, 0.053, None),  # 5
    (-140.242, 0.231, (1.6613, 20.37)),
    (48.61, 0.064, None),
    (-23.864, 0.491, (1.5352, 56.09)),
    (-1.833, 0.459, None),
    (-0.961, 0.214, (1.6713, 19.24)),  # 10
    (-1.227, 0.068, None),
    (1.114, 0.714, (1.5352, 56.09)),
    (1.081, 1.891, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (20.436, 2.248e-01, -2.4139e-01, 1.5315e+00, -2.8831e+00, -8.4183e+00, 4.0172e+01, -4.4564e+01, 0.0, 0.0),
    3: (31.493, 4.1818e-01, -2.3644e-01, 1.1331e+00, 4.8275e-01, -7.2351e+00, 9.347e+00, 3.7838e+00, 0.0, 0.0),
    4: (73.961, 8.152e-02, -2.0852e-01, -1.8057e-01, 1.349e+00, 1.7085e+00, -2.0526e+01, 2.2223e+01, 0.0, 0.0),
    5: (51.79, -1.4232e-01, -1.6227e-01, -9.5582e-02, 1.6582e-01, -1.6321e-01, 6.5198e-02, 7.4103e-02, 0.0, 0.0),
    6: (160.02, -1.6468e-01, -1.7376e-01, -1.105e-01, 1.2256e-01, -2.3147e-02, -1.9319e-01, 2.3616e-01, 0.0, 0.0),
    7: (-43020.0, -9.3115e-02, -9.8914e-02, -3.3602e-02, 1.1461e-02, 2.1895e-03, -3.6734e-02, 4.088e-02, 0.0, 0.0),
    8: (213.92, -1.0065e-01, 1.0727e-02, -4.6622e-03, -4.4735e-02, -2.3915e-02, 8.6373e-02, -1.6851e-02, -3.8369e-03, -4.3784e-03),
    9: (1.015, -1.1902e-01, 7.7959e-02, 2.4582e-02, 7.7672e-04, 4.732e-03, 2.2563e-03, -1.5891e-03, -6.5774e-04, 1.5886e-04),
    10: (-5.707, 2.032e-02, -2.2509e-03, 1.0285e-02, -4.1114e-04, -4.3574e-03, -1.2773e-03, 1.999e-03, -5.05e-05, -1.9863e-04),
    11: (-6.7838, 7.1549e-02, -9.5155e-03, -3.4134e-04, 3.9964e-04, 1.0284e-04, -7.374e-06, -2.4893e-05, 5.5422e-06, -7.4077e-07),
    12: (-3.1063, -4.8691e-02, 6.3858e-03, 1.5795e-04, -1.0319e-05, -3.0077e-06, -2.5122e-06, 4.2897e-07, 3.873e-09, -2.623e-09),
    13: (-2.6829, -4.1994e-02, 8.7939e-03, -1.0158e-03, 5.2515e-05, 2.4152e-07, 1.3549e-08, -1.734e-08, 4.5283e-10, 1.5474e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287611B2/embodiment-3")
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
