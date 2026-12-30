"""Zoom lens, 7 elements, 38.9 to 111.94 mm, f/3.62 to 9.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (4.081, 12.573, 9.669172),
    2: (9.883, 6.352, 32.04827),
    3: (15.936, 2.88, 64.05874),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00010126723, 0.0, -1.0718036e-06, 0.0, 7.3987697e-10, 0.0, 5.6968173e-11, 0.0, -1.441422e-12, 0.0, 5.8742733e-16, 0.0, 5.1688259e-17),
    6: (0.0, 0.0, -7.8735391e-05, 0.0, -1.6288561e-06, 0.0, 2.2410632e-08, 0.0, -1.9247309e-10, 0.0, -1.4501733e-12, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.00034470686, 0.00023008151, -4.0972197e-05, 4.2710106e-06, 7.1600003e-08, -4.2456378e-08, -3.9633816e-10, 3.1118291e-10, 7.2490426e-12, -1.8483754e-12, 5.4285163e-16, 5.7168123e-16, 8.9417486e-17, 1.018828e-17),
    12: (0.0, -0.00032130132, 0.0001190451, -1.2503235e-05, -2.8083488e-07, 3.7825719e-08, 3.8436424e-08, -6.3265745e-09, 1.1170748e-10, 2.8043181e-11, -1.4326286e-12, -1.4113636e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-20.058, 1.513, 1.7725),  # 1
        (-34.58, 0.388, None),
        (-1117.518, 4.08, 1.48749),
        (-22.622, d4, None),
        (21.932, 2.249, 1.84666),  # 5
        (17.785, 6.213, None),
        (-418.48, 4.204, 1.48749),
        (-14.788, 0.86, None),
        (107.418, 1.36, 1.48749),
        (-272.028, d10, None),  # 10
        (-26.549, 4.08, 1.5834),
        (-17.15, 2.721, None),
        (-12.101, 1.009, 1.7725),
        (-147.813, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
