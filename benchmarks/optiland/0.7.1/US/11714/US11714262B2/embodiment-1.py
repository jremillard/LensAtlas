"""US11714262B2/embodiment-1: miniature camera lens, 5 elements, 3.266 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.266 / 2.48
HALF_FIELD = 41.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.058, None),  # 1: stop
    (1.905, 1.22, (1.5444, 55.82)),
    (-25.683, 0.057, None),
    (-19.296, 0.22, (1.67, 19.39)),
    (9.353, 0.221, None),  # 5
    (-12.11, 0.268, (1.64, 23.54)),
    (16.771, 0.209, None),
    (2.276, 0.56, (1.5444, 55.82)),
    (-2.251, 0.169, None),
    (2.972, 0.39, (1.5346, 55.69)),  # 10
    (0.788, 0.283, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.563, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-14.561, 2.6442e-01, -4.9623e-01, -7.5726e-02, 1.0212e+01, -5.6993e+01, 1.5974e+02, -2.4896e+02, 2.0053e+02, -6.163e+01),
    3: (449.33, -4.7881e-01, 2.6995e+00, -1.839e+01, 7.8246e+01, -2.0262e+02, 3.2671e+02, -3.2363e+02, 1.8091e+02, -4.3615e+01),
    4: (409.03, -5.5961e-01, 3.6521e+00, -2.455e+01, 9.9512e+01, -2.3434e+02, 3.2579e+02, -2.5654e+02, 9.8394e+01, -1.0925e+01),
    5: (30.058, -1.466e-01, 2.424e+00, -1.6453e+01, 6.0646e+01, -1.3388e+02, 1.8272e+02, -1.5108e+02, 6.9209e+01, -1.3435e+01),
    6: (110.76, -1.5187e-01, 2.9487e+00, -1.4609e+01, 4.0283e+01, -7.1058e+01, 8.2648e+01, -6.1915e+01, 2.2753e+01, -5.8381e+00),
    7: (168.09, -5.2002e-01, 2.6344e+00, -8.357e+00, 1.5743e+01, -1.8688e+01, 1.4038e+01, -6.379e+00, 1.5569e+00, -1.4741e-01),
    8: (-26.703, -8.3803e-02, 3.8651e-01, -7.5425e-01, 9.0687e-01, -8.4386e-01, 6.0621e-01, -3.1349e-01, 9.5921e-02, -1.2238e-02),
    9: (-0.1419, 2.0836e-02, 3.9405e-02, 2.4588e-01, -3.6587e-01, 2.0818e-01, -5.8568e-02, 7.7998e-03, -2.6138e-04, -2.6062e-05),
    10: (-92.887, -5.6883e-01, 5.1139e-01, -2.6874e-01, 1.1576e-01, -4.4088e-02, 1.2977e-02, -2.523e-03, 2.7984e-04, -1.3329e-05),
    11: (-4.8736, -2.5664e-01, 2.6211e-01, -2.0468e-01, 1.1613e-01, -4.5901e-02, 1.1957e-02, -1.928e-03, 1.7306e-04, -6.5826e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714262B2/embodiment-1")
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
