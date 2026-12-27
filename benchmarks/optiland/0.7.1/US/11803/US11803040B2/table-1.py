"""US11803040B2/table-1: miniature camera lens, 9 elements, 5.229 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.229 / 1.9
HALF_FIELD = 40.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.061, None),  # 1: stop
    (6.599, 0.328, (1.64, 23.54)),
    (4.775, 0.434, None),
    (2.572, 0.758, (1.5444, 55.82)),
    (2834.115, 0.109, None),  # 5
    (3.014, 0.247, (1.64, 23.54)),
    (2.267, 0.418, None),
    (9.343, 0.394, (1.5444, 55.82)),
    (-10.369, 0.08, None),
    (-7.79, 0.22, (1.5444, 55.82)),  # 10
    (10.863, 0.197, None),
    (11.42, 0.437, (1.5444, 55.82)),
    (-11.933, 0.145, None),
    (-6.098, 0.22, (1.64, 23.54)),
    (-15.883, 0.166, None),  # 15
    (2.532, 0.608, (1.5444, 55.82)),
    (4.541, 0.733, None),
    (12.94, 0.891, (1.5308, 55.79)),
    (2.344, 0.487, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.45, -5.6286e-03, -3.7248e-03, 5.934e-03, -3.0245e-03, 8.4115e-04, -1.3077e-04, 8.9923e-06, -1.2222e-09, -1.7712e-08),
    3: (-11.912, -6.7226e-03, -6.2712e-03, 1.299e-02, -7.9238e-03, 2.6682e-03, -4.9819e-04, 4.081e-05, -1.5289e-07, -1.113e-07),
    4: (-0.24726, -7.9113e-03, -8.3999e-04, 2.8432e-03, -1.1917e-03, 2.8298e-04, -5.1942e-06, -5.3328e-06, 1.6707e-06, -1.1539e-06),
    5: (-643.57, -3.6132e-02, 3.5403e-02, -2.3555e-02, 9.4779e-03, -1.7223e-03, 4.8924e-05, 2.096e-06, -6.5612e-08, 5.95e-07),
    6: (-9.3197, -4.1429e-02, 4.4951e-02, -2.5108e-02, 8.1652e-03, -1.4702e-03, 5.2308e-05, -3.6475e-07, -2.3715e-06, 1.8932e-06),
    7: (-9.6064, 3.3599e-02, -2.3202e-02, 2.3432e-02, -1.2137e-02, 2.8574e-03, -1.4161e-04, -4.3377e-05, -4.2606e-07, 9.4985e-07),
    8: (-19.501, -1.2615e-02, -1.051e-03, 3.2295e-03, -7.6921e-04, 8.8586e-05, -1.0115e-04, 4.7905e-05, -2.0331e-06, -3.0565e-06),
    9: (-20.685, 1.4429e-03, -4.5772e-04, 1.1348e-04, 1.5913e-04, 4.1359e-05, -8.3518e-06, -9.1167e-06, -2.4177e-06, 8.3682e-07),
    10: (-8.7007, 2.5057e-03, 7.1252e-04, 2.6375e-05, -4.9511e-05, -5.1693e-06, 1.4652e-05, 7.5468e-06, 9.4741e-07, -1.4482e-06),
    11: (-198.61, -1.8818e-03, -7.9534e-03, 3.7807e-04, 2.9147e-04, -1.4247e-04, -2.0028e-05, 1.1287e-05, -4.7768e-07, 1.025e-08),
    12: (9.9518, -1.0864e-02, -3.5968e-03, 8.0131e-05, -7.2492e-04, -1.5445e-04, 3.0295e-05, 1.8437e-05, 3.6387e-07, 2.3503e-07),
    13: (27.512, -4.194e-02, 2.0824e-02, -6.6828e-03, -2.8329e-03, 2.6407e-03, -7.5626e-04, 8.6654e-05, 4.0495e-07, 8.6692e-08),
    14: (4.6276, -1.0186e-02, 2.6537e-02, -2.0488e-02, 8.186e-03, -1.5288e-03, 9.1584e-05, 8.1963e-07, -8.4063e-08, -7.0669e-10),
    15: (-266.66, -2.7895e-02, 1.7744e-02, -7.5218e-03, 2.4873e-03, -4.7424e-04, 3.6621e-05, -1.9551e-07, -2.0203e-10, -1.3526e-09),
    16: (-4.8059, -9.9754e-03, -4.6352e-03, -5.4993e-04, 8.5835e-05, -8.7309e-06, 4.4936e-06, -2.5331e-07, 1.1455e-09, -1.7601e-10),
    17: (-6.4522, 1.8857e-02, -1.337e-02, 2.1944e-03, -1.6181e-04, 7.6752e-06, -4.634e-07, 1.6893e-08, 2.4953e-12, 1.2914e-12),
    18: (5.2019, -8.4214e-02, 1.7055e-02, -1.1538e-03, -3.4504e-05, 9.2845e-06, -4.824e-07, 8.3405e-09, -6.1472e-13, -1.6856e-13),
    19: (-1.1168, -8.0358e-02, 2.0549e-02, -3.9457e-03, 4.8857e-04, -3.6218e-05, 1.448e-06, -2.3838e-08, 2.0043e-14, 1.348e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11803040B2/table-1")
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
