"""US11333854B2/table-13: miniature camera lens, 7 elements, 4.567 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.567 / 1.44
HALF_FIELD = 39.735

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.641, None),  # 1: stop
    (2.035, 1.141, (1.5378, 74.7)),
    (12.096, 0.049, None),
    (11.458, 0.203, (1.661, 20.53)),
    (5.536, 0.418, None),  # 5
    (-28.215, 0.157, (1.661, 20.53)),
    (-17.391, 0.089, None),
    (22.075, 0.438, (1.5444, 55.82)),
    (14.744, 0.417, None),
    (-39.013, 0.453, (1.5444, 55.82)),  # 10
    (-2.113, 0.02, None),
    (-96.605, 0.303, (1.661, 20.53)),
    (26.753, 0.516, None),
    (-3.414, 0.34, (1.5444, 55.82)),
    (4.056, 0.625, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.48818, -1.074e-03, 1.3185e-02, -1.6884e-02, 1.1653e-02, -4.5904e-03, 7.7578e-04, -4.3541e-05, 0.0),
    3: (1.1242, 1.262e-01, -3.6881e-01, 4.3075e-01, -2.8472e-01, 1.0963e-01, -2.2988e-02, 2.0287e-03, 0.0),
    4: (57.249, 1.6401e-01, -4.1108e-01, 5.1146e-01, -3.7999e-01, 1.8182e-01, -5.1476e-02, 6.6397e-03, 0.0),
    5: (13.039, 8.4524e-02, -1.8794e-01, 3.458e-01, -4.4857e-01, 3.794e-01, -1.7749e-01, 3.5082e-02, 0.0),
    6: (-166.13, 1.2591e-01, -3.6931e-01, 6.1843e-01, -6.6714e-01, 3.9683e-01, -1.1876e-01, 1.4189e-02, 0.0),
    7: (91.686, 2.396e-01, -8.1613e-01, 1.5771e+00, -1.9075e+00, 1.4128e+00, -6.3839e-01, 1.6628e-01, -1.9357e-02),
    8: (0.0, 1.1382e-01, -6.0162e-01, 1.0251e+00, -9.6662e-01, 5.0076e-01, -1.3173e-01, 1.3722e-02, 0.0),
    9: (0.0, -2.4482e-02, -8.4377e-02, 7.4285e-02, -1.047e-02, -2.9114e-02, 2.1203e-02, -5.6135e-03, 5.2209e-04),
    10: (477.57, -6.1862e-02, 2.1789e-01, -2.8306e-01, 1.9366e-01, -7.7314e-02, 1.6351e-02, -1.4021e-03, 0.0),
    11: (-7.8083, 4.4937e-02, 2.8091e-02, -1.2438e-01, 1.2797e-01, -7.0388e-02, 2.1671e-02, -3.4839e-03, 2.272e-04),
    12: (-1415.9, 2.407e-01, -3.1441e-01, 1.7152e-01, -5.2787e-02, 5.2522e-03, 1.4204e-03, -4.0769e-04, 2.8923e-05),
    13: (-99.474, 1.6834e-01, -2.1225e-01, 1.1275e-01, -3.8237e-02, 8.1213e-03, -1.0177e-03, 6.9217e-05, -2.0213e-06),
    14: (-0.20681, -4.7255e-03, -7.1033e-02, 5.0947e-02, -1.5839e-02, 2.7512e-03, -2.7861e-04, 1.5464e-05, -3.6474e-07),
    15: (-8.629, -8.4277e-02, 1.2422e-02, 2.2961e-03, -9.388e-04, 7.9039e-05, 5.1689e-06, -1.1658e-06, 5.1389e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11333854B2/table-13")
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
