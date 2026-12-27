"""US11892605B2/table-13: camera lens, 6 elements, 11.6 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.6 / 2.23
HALF_FIELD = 32.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.892, None),  # 1: stop
    (8.306, 0.89, (1.5444, 55.82)),
    (-25.146, 0.718, None),
    (6.706, 0.35, (1.64, 23.54)),
    (3.606, 0.74, None),  # 5
    (-17.28, 0.57, (1.5444, 55.82)),
    (-14.557, 0.03, None),
    (11.371, 0.424, (1.64, 23.54)),
    (11.5, 0.558, None),
    (11.46, 0.624, (1.5444, 55.82)),  # 10
    (-12.058, 5.623, None),
    (-13.353, 2.376, (1.5444, 55.82)),
    (9.605, 1.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.1084, -5.9182e-04, 1.6412e-05, -2.9967e-05, 9.2372e-06, -1.6765e-06, 1.8541e-07, -1.2219e-08, 4.4946e-10, -7.0513e-12),
    3: (-6.572, 3.1421e-03, -5.5803e-04, 8.5897e-05, -8.4413e-06, 1.7716e-07, 7.7892e-08, -1.0541e-08, 5.7909e-10, -1.2297e-11),
    4: (-5.9269, -1.0401e-02, -5.0886e-04, -1.6404e-04, 2.4207e-04, -9.9605e-05, 2.3056e-05, -3.1242e-06, 2.3029e-07, -7.1604e-09),
    5: (-3.4561, -6.8107e-03, -7.2057e-04, -2.3155e-04, 3.2835e-04, -1.3165e-04, 2.7903e-05, -3.2313e-06, 1.8756e-07, -4.0365e-09),
    6: (42.992, 4.4968e-03, -3.2943e-03, 1.1877e-03, -4.177e-04, 1.5888e-04, -5.2952e-05, 1.0896e-05, -1.1643e-06, 4.9796e-08),
    7: (27.136, -1.5651e-03, -7.3109e-03, 4.472e-03, -1.4014e-03, 2.2433e-04, -1.3724e-05, -7.2894e-07, 1.3682e-07, -4.742e-09),
    8: (-22.591, -5.8346e-03, 6.1115e-04, 4.7016e-04, 3.1241e-04, -3.0958e-04, 9.9435e-05, -1.5932e-05, 1.2959e-06, -4.285e-08),
    9: (1.3878, -1.2953e-02, 6.1871e-03, -2.8499e-03, 1.3063e-03, -4.0878e-04, 7.7882e-05, -8.3655e-06, 4.4097e-07, -7.7479e-09),
    10: (-1.0709, -1.0076e-02, 1.4902e-03, -4.1279e-04, 4.1478e-05, 4.6956e-05, -2.304e-05, 4.8382e-06, -4.8982e-07, 1.9397e-08),
    11: (11.528, -1.1137e-03, 4.5159e-04, -5.7643e-04, 3.5561e-04, -1.2818e-04, 2.988e-05, -4.3005e-06, 3.5365e-07, -1.2704e-08),
    12: (-6.5493, -4.6164e-03, 1.3537e-04, -1.1308e-06, -2.3894e-07, 2.5291e-08, -8.4301e-10, 9.1646e-12, 0.0, 0.0),
    13: (-1.6691, -3.0076e-03, 1.0178e-04, -1.8895e-06, -1.7842e-08, 1.3526e-09, -2.0283e-11, 1.2134e-13, -2.624e-16, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892605B2/table-13")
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
