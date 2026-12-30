"""Wide-angle lens, 6 elements, 5.05 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.6601, 0.0016495, -3.8289e-05, 6.2502e-07, -4.9887e-09, -1.0683e-11, 5.1016e-13, -2.4605e-15, 0.0, 0.0),
    2: (0.9946, -0.01186, 0.0021876, -0.00024709, 2.0221e-05, -1.1211e-06, 3.836e-08, -5.9681e-10, 0.0, 0.0),
    3: (-12.5639, -0.0036441, 0.0050212, -0.0013779, 0.00016487, -1.0377e-05, 3.3977e-07, -4.5892e-09, 0.0, 0.0),
    4: (-0.4681, 0.0061948, 0.0077775, -0.0023816, 3.4275e-05, 5.4825e-05, -6.9368e-06, 2.6907e-07, 0.0, 0.0),
    5: (1.2883, 0.0039117, -0.00022084, 6.3049e-05, -6.2904e-05, 1.5235e-05, -1.4788e-06, 5.5816e-08, 0.0, 0.0),
    6: (68.2519, 0.021563, -0.017667, 0.015244, -0.0098971, 0.004057, -0.00091463, 8.6056e-05, 0.0, 0.0),
    8: (-91.8624, 0.036271, -0.02748, 0.018977, -0.010185, 0.0034306, -0.00063574, 4.8145e-05, 0.0, 0.0),
    9: (1.2396, 0.0022128, -0.0007052, -0.00084535, 0.00013524, 2.8205e-05, -7.9046e-06, 4.2627e-07, 0.0, 0.0),
    10: (2.3367, 0.0011539, 0.0031154, -0.0013329, -0.00030246, 0.0001917, -2.9714e-05, 1.5472e-06, 0.0, 0.0),
    11: (90.9983, -0.0060495, 0.0057079, -0.001698, 0.00022107, -4.5962e-06, -1.5916e-06, 6.4429e-08, 1.1696e-08, -8.0357e-10),
    12: (-11.5787, -0.0016546, -0.00020836, 7.5e-05, -8.7708e-06, 5.6918e-07, -2.2343e-08, 5.2488e-10, -6.7647e-12, 3.6699e-14),
    13: (-20.8752, 0.0030073, -0.00081655, 8.8358e-05, -6.3577e-06, 3.3357e-07, -1.2659e-08, 3.2337e-10, -4.8867e-12, 3.2595e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.6382, 1.2081, 1.55),  # 1
    (6.0759, 1.3035, None),
    (5.4044, 0.7693, 1.55),
    (3.5287, 1.7452, None),
    (7.0833, 3.1357, 1.75),  # 5
    (-26.4569, 0.0311, None),
    (INF, 0.0919, None),
    (10.2522, 2.4201, 1.55),
    (-4.1566, 0.3159, None),
    (-5.5482, 0.4953, 1.68),  # 10
    (28.4895, 1.1712, None),
    (6.4841, 2.5523, 1.55),
    (183.4223, 3.7207, None),
    (INF, 0.3, 1.51),
    (INF, 1.3818, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164084B2/table-7")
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
