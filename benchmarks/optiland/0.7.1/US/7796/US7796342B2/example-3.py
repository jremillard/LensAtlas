"""Capsule endoscope objective, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it
DISTANCE = 24.3625  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, -0.031911, -0.013237, 0.0026667, 0.001009, 0.00016604, -4.8482e-06, -1.4417e-05, -5.8184e-06, -1.5724e-06, -1.6519e-07, 7.8017e-08, 5.7448e-08, 1.9743e-08, 1.3443e-09, -2.2787e-09, -4.9358e-10, 1.4347e-10, 1.6018e-13),
    4: (-1.0, -0.72213, 1.0601, -0.32718, -0.41593, -0.035206, 0.23279, 0.16234, -0.050788, -0.14257, 0.051202, 0.013674, -0.005557, -5.0334e-05, 1.6869e-17, 6.9935e-19, -9.2841e-17, -5.1143e-16, -2.1203e-17),
    6: (-1.0, 0.0065178, -6.7047e-05, -0.053129, 0.0069474, 0.035489, -8.0267e-05, -0.012559, -0.0085493, 0.00059519, 0.016546, -0.010997, 0.0017577, 0.00012639, -1.432e-07, 4.9356e-09, 3.4281e-17, 9.1722e-19, 3.8025e-20),
    7: (-1.0, -0.0038364, 0.015483, -0.010465, 0.0012919, -0.0076095, 0.0026037, 0.0011487, 0.00087078, 2.402e-05, -0.00083396, -0.00012885, 0.0002942, -2.4577e-05, -1.2654e-05, -1.4738e-07, 4.9787e-10, 1.202e-21, 5.8918e-20),
    11: (-1.0, -0.035805, 0.046875, -0.014934, -0.00080459, 0.00074194, 0.0001406, -9.2904e-06, -9.8806e-06, -3.2675e-06, -7.1004e-07, -3.9997e-08, 3.3395e-08, 2.5653e-08, 1.1006e-08, 3.1808e-09, -4.5905e-10, -3.1571e-10, -1.5121e-11),
    12: (-1.0, 0.071495, 0.0017164, -0.00083989, -0.0010037, -0.00040258, -9.5516e-05, 1.9474e-05, 3.7285e-05, 6.2802e-07, 3.3755e-07, -1.8678e-07, -1.3249e-07, -4.0694e-08, -8.1148e-09, 1.3025e-09, 2.9595e-09, -1.6047e-10, -9.2263e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.0255, 1.9297, 1.575),  # 1
    (11.0958, 9.8032, None),
    (4.5962, 1.2061, 1.53039),
    (0.7626, 1.8407, None),
    (INF, 0.6628, None),  # 5
    (29.9508, 1.9689, 1.53039),
    (-2.0294, 0.2413, None),
    (-29.3124, 0.7236, 1.92286),
    (4.8243, 3.7077, 1.72916),
    (-5.0041, 0.2412, None),  # 10
    (4.2899, 2.412, 1.53039),
    (-2.6662, 0.4646, None),
    (INF, 1.3146, 1.5592),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7796342B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
