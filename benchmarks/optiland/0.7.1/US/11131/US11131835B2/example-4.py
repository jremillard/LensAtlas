"""Miniature camera lens, 5 elements, 3.94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3623652, -0.02301663, 0.2776364, -0.8602113, 1.6176, -1.739619, 1.009875, -0.244, 0.0, 0.0),
    3: (0.0, -0.1015925, 0.1737286, -0.1673985, 0.02432356, 0.2378096, -0.3131118, 0.1152604, 0.0, 0.0),
    4: (0.5620871, -0.1775225, 0.4856179, -0.7281898, 0.7974302, -0.4054231, -0.08529055, 0.1194529, 0.0, 0.0),
    5: (-5.603531, -0.04692701, 0.3477112, -0.1704941, -0.9603807, 3.441896, -4.511002, 2.277353, 0.0, 0.0),
    6: (0.0, -0.09478357, -0.9089195, 5.950122, -23.8249, 58.58529, -87.99711, 77.14298, -34.87274, 5.630094),
    7: (0.0, -0.1629287, 0.267163, -1.37618, 3.794339, -6.071245, 5.750399, -3.047796, 0.7975242, -0.07362294),
    8: (0.0, 0.02213665, -0.164767, 0.2553021, -0.2808731, 0.2064987, -0.09154503, 0.02346485, -0.003221564, 0.0001843476),
    9: (-5.863885, -0.1400553, 0.1942153, -0.2696324, 0.2853964, -0.178286, 0.06493708, -0.01365712, 0.001537816, -7.173496e-05),
    10: (-0.3340484, -0.1313673, 0.01655381, 0.08276029, -0.0651815, 0.02440675, -0.005332544, 0.0006958247, -5.04618e-05, 1.570298e-06),
    11: (-8.395325, -0.1216473, 0.07688223, -0.03604905, 0.01186768, -0.002695108, 0.000404608, -3.747776e-05, 1.906639e-06, -4.00167e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5172, None),  # 1
    (1.3536, 0.6868, 1.544),
    (4.9422, 0.0888, None),
    (6.4427, 0.205, 1.671),
    (2.9394, 0.3834, None),  # 5
    (INF, 0.3, 1.661),
    (INF, 0.4324, None),
    (-8.7094, 0.7383, 1.544),
    (-1.145, 0.1566, None),
    (-5.093, 0.4897, 1.535),  # 10
    (1.3156, 0.3, None),
    (INF, 0.21, 1.517),
    (INF, 0.5834, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11131835B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
