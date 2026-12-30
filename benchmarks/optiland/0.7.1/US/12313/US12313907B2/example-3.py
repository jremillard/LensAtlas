"""Miniature camera lens, 5 elements, 5.84 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.002360111, -0.002532439, 0.01222467, -0.01148918, 0.00453764, 0.0, 0.0),
    3: (0.0, -0.1029233, 0.2875278, -0.29918, 0.1685134, -0.04288997, 0.0, 0.0),
    4: (0.0, -0.2987961, 0.8565776, -1.175185, 1.004998, -0.5171166, 0.123564, -0.00674431),
    5: (0.0, -0.3107843, 0.9017832, -1.250859, 1.206544, -0.4851842, -0.1754416, 0.1599663),
    6: (0.0, -0.2008954, 0.2524251, 0.3445972, -0.8881592, 0.9593519, -0.53231, 0.1170526),
    7: (0.0, -0.1064039, 0.1039374, 0.4197412, -0.835553, 0.7286866, -0.2322618, 0.0),
    8: (0.0, -0.1848255, 0.135047, -0.2452407, 0.4689614, -0.5140055, 0.2794031, -0.06597909),
    9: (0.0, -0.1659011, 0.1716819, -0.2667411, 0.3866201, -0.3112977, 0.1232119, -0.01911433),
    10: (0.0, -0.1108742, -0.087586, 0.1169655, -0.05369765, 0.001318656, -0.001724975, 9.439471e-05),
    11: (0.0, -0.08063112, -0.008392601, 0.01541004, -0.01127344, 0.004881495, -0.001020647, 7.961936e-05),
    12: (0.0, -0.08533413, 0.1377568, -0.1202921, 0.05250354, -0.0120799, 0.00142045, -6.779891e-05),
    13: (0.0, -0.1109971, 0.07592637, -0.03698047, 0.01074372, -0.001819327, 0.0001721253, -7.169827e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5907, None),  # 1
    (1.5346, 0.8559, 1.544),
    (8.7385, 0.1171, None),
    (6.167, 0.24, 1.661),
    (2.4017, 0.2659, None),  # 5
    (3.9394, 0.27, 1.535),
    (4.5849, 0.5854, None),
    (INF, 0.24, 1.661),
    (INF, 0.7564, None),
    (87.9816, 0.3371, 1.544),  # 10
    (4.0169, 0.2344, None),
    (-13.8533, 0.6678, 1.661),
    (-22.0494, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.3103, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12313907B2/example-3")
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
