"""Camera lens, 10 elements, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.144345, -5.7367e-05, -3.012e-06, 3.5851e-08, -4.3236e-09),
    2: (1.0, 5.0569e-05, 2.2151e-06, 2.7148e-08, 1.1914e-08),
    3: (-0.429519, -7.1341e-05, -3.2949e-06, 6.2075e-08, 6.857e-09),
    4: (-1.372837, 1.276e-05, -8.8729e-07, -1.6016e-07, -8.0876e-09),
    5: (1.878695, 2.5966e-05, 8.3768e-07, -6.0648e-08, -1.7604e-08),
    6: (-0.962142, -8.4395e-05, -5.1579e-06, -1.9737e-07, 2.4475e-08),
    7: (0.993781, 0.0001944, 1.317e-05, 3.8848e-07, -1.8762e-08),
    8: (-0.927218, -0.00011313, -1.4988e-05, -6.7674e-07, 3.4681e-08),
    9: (1.84179, -0.00016171, -8.9479e-06, 2.5891e-08, 2.2104e-07),
    10: (1.0, 0.00025366, 7.6392e-06, -9.6552e-07, -8.0659e-07),
    11: (-1.0, -0.00050139, -4.8024e-05, -5.9957e-06, -4.5267e-07),
    12: (0.139846, 0.0001729, -2.9764e-05, 5.8472e-06, 1.1252e-06),
    13: (0.3852, 0.0011505, 0.00021358, 1.0196e-05, 4.1219e-06),
    14: (0.706629, 2.0068e-05, -3.7812e-05, -2.4639e-05, -1.6111e-05),
    15: (-10.0, -0.0016008, -0.00035388, -6.8098e-05, -1.2231e-05),
    16: (1.0, 0.0037834, 0.00041548, -3.4326e-05, 2.6467e-05),
    17: (-0.574096, 0.0026144, -0.00014916, 5.6093e-05, -2.4597e-05),
    18: (-10.0, 0.0018359, 0.00030244, -8.3205e-06, -1.1236e-05),
    19: (1.787999, -0.0051498, 5.9412e-06, 3.8163e-05, -1.576e-06),
    20: (0.034682, -0.0081777, 0.0003174, 5.2091e-06, 2.3642e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.49851, 1.483, 1.5348),  # 1
    (25.85103, 0.2, None),
    (9.9135, 1.022, 1.5348),
    (-43.02622, 0.252, None),
    (-65.51767, 0.4, 1.604126),  # 5
    (10.21247, 0.364, None),
    (12.72517, 0.689, 1.65038),
    (30.03614, 0.283, None),
    (205.53638, 0.405, 1.5974),
    (12.33428, 0.288, None),  # 10
    (17.01529, 0.4, 1.595511),
    (4.34078, 0.4, None),
    (3.65713, 1.025, 1.5348),
    (14.7872, 0.402, None),
    (59.48557, 0.4, 1.589673),  # 15
    (7.74161, 3.7, None),
    (-4.22852, 0.4, 1.5441),
    (80.77905, 1.772, None),
    (9.93795, 1.401, 1.65038),
    (-16.63131, 1.4, None),  # 20
    (INF, 0.11, 1.5168),
    (INF, 0.4, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11054615B2/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
