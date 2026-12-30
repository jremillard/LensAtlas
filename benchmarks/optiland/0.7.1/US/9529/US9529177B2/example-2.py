"""Miniature camera lens, 5 elements, 3.89 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (-0.05833702, 0.067728011, -1.1924064, 3.3538051, 3.1252559, -44.461249, 119.32749, -156.39909, 103.97295, -28.152748),
    3: (-9.9683351, -0.14262294, 0.15859261, -2.6486639, 13.09513, -34.791929, 54.145477, -49.731362, 25.199275, -5.5080569),
    4: (11.491128, -0.073353333, 1.5273929, -2.6829713, -5.678912, 33.811153, -67.920503, 72.086228, -39.926134, 9.0584398),
    5: (-11.000009, 0.17629306, 0.45833825, -1.8713456, 5.3387048, -12.492119, 20.599903, -21.639648, 12.983465, -3.3490428),
    6: (-1.60216677, -0.23146859, 2.0546312, -8.414057, 25.504013, -53.220552, 73.436554, -62.874972, 29.938998, -6.0333231),
    7: (-4.6129815, -1.0722291, 2.2559092, -2.0209435, 1.4665871, -4.2523862, 10.190754, -11.481348, 6.1400542, -1.2799898),
    8: (9.0, -0.097215398, 2.079417, -9.7204062, 22.180122, -29.946842, 25.15535, -12.919475, 3.7012619, -0.45135214),
    9: (-2.4956909, -0.33467284, 0.30684809, -0.14952634, 0.23593894, -0.3306581, 0.22115426, -0.067496931, 0.0026327363, 0.0023401424),
    10: (-2.949862, 0.094319987, -0.28588467, 0.7707408, -1.5423801, 1.8692291, -1.3752078, 0.61009383, -0.15076183, 0.015957035),
    11: (1.9375442, 0.013476585, -0.010217624, 0.050978785, -0.25906706, 0.38554666, -0.28375561, 0.11478965, -0.024436764, 0.0021344309),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (2.2066, 0.6481, 1.54488),
    (-2.9267, 0.0996, None),
    (-3.9204, 0.258, 1.63351),
    (400.3962, 0.6326, None),  # 5
    (-0.9879, 0.4158, 1.54488),
    (-0.7465, 0.1145, None),
    (-400.3603, 0.5227, 1.63351),
    (4.3891, 0.3398, None),
    (-3.6264, 0.55, 1.54488),  # 10
    (7.4036, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.4227, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9529177B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
