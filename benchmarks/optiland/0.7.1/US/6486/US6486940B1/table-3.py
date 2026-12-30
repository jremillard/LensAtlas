"""Lithography lens with a beam splitter and an aspheric mirror for 193 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.0257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    6: (0.0, -5.74812e-09, 1.78952e-13, 3.56502e-18, -4.29928e-22, 1.07476e-25, -7.13558e-30, 0.0, 0.0),
    16: (0.0, 3.46415e-09, -2.46236e-13, 2.98339e-21, 3.46678e-21, -1.1476e-24, 1.97684e-28, -1.7444e-32, 6.27538e-37),
    25: (0.0, 1.61839e-09, 1.11129e-13, 5.08685e-18, -5.96371e-23, 5.45877e-26, -5.30479e-30, 3.27535e-34, -5.74203e-39),
    38: (0.0, 6.79788e-08, 2.28037e-11, 4.76211e-15, 2.35042e-18, -3.36512e-22, 2.71804e-25, 0.0, 0.0),
    40: (0.0, -1.85475e-07, -5.95105e-11, 2.46369e-14, -3.41676e-17, 2.68515e-25, 1.36619e-30, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.0, 1.5602),  # 1
    (INF, 5.9995, None),
    (INF, 17.8788, 1.5602),
    (-1637.51, 4.5575, None),
    (-1237.3096, 19.5803, 1.5602),  # 5
    (260.4512578493, 7.4171, None),
    (364.2097, 25.6054, 1.5602),
    (-674.523, 25.3077, None),
    (-185.3015, 30.8746, 1.5602),
    (-283.9553, 1.5004, None),  # 10
    (332.0965, 42.12, 1.5602),
    (-480.2185, 100.073, None),
    (INF, -64.0738, "mirror"),
    (-197.3304, -30.0, 1.5602),
    (-362.9388, -38.3129, None),  # 15
    (244.6872285501, -30.2428, 1.5602),
    (303.693, -2.0, None),
    (-686.9764, -19.1575, 1.5602),
    (-140.3749, -25.213, None),
    (INF, -91.0, 1.5602),  # 20
    (INF, 91.0, "mirror"),
    (INF, 1.7156, None),
    (INF, 6.0, 1.5602),
    (INF, 23.4104, None),
    (-344.6469436709, -23.4104, "mirror"),  # 25
    (INF, -6.0, 1.5602),
    (INF, -1.7156, None),
    (INF, -91.0, 1.5602),
    (INF, -68.0, 1.5602),
    (INF, -1.7156, None),  # 30
    (INF, -4.4503, 1.5602),
    (INF, -0.5, None),
    (-294.387, -22.3559, 1.5014548),
    (285.2516, -0.5, None),
    (-90.0227, -15.3841, 1.5014548),  # 35
    (-143.4682, -0.5, None),
    (-86.3937, -16.8094, 1.5014548),
    (-67.7253951946, -4.2386, None),
    (-91.3982, -35.1077, 1.5014548),
    (-245.3433825983, -1.2404, None),  # 40
    (-193.8008, -5.2755, 1.5014548),
    (-584.4706, -1.0, None),
    (INF, -0.9, 1.5602),
    (INF, -2.3, None),  # 44
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6486940B1/table-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
