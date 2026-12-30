"""Miniature camera lens, 7 elements, 6.6 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 5.28787

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7185, -0.00073448, -0.00044377, -3.5809e-05, -1.0387e-06, -2.9789e-06, -1.0848e-06, 5.288e-07, -6.1397e-08, 2.2929e-09),
    2: (-99.0, 0.015688, -0.018897, 0.010025, -0.0035407, 0.00084346, -0.00013307, 1.3331e-05, -7.6611e-07, 1.922e-08),
    4: (80.1368, 0.022117, -0.021357, 0.012482, -0.0044192, 0.0010436, -0.00016564, 1.6956e-05, -1.0144e-06, 2.6791e-08),
    5: (-2.0989, 0.018412, -0.018237, 0.011131, -0.0037973, 0.00097064, -0.00020151, 3.0412e-05, -2.7829e-06, 1.1159e-07),
    6: (-7.712, 0.0079077, -0.011089, 0.0032269, 0.00056985, -0.00046185, 9.1589e-05, -5.9193e-06, -3.2324e-07, 4.3641e-08),
    7: (-99.0, -0.030616, 0.016295, -0.0020568, -0.0012565, 0.00057762, -0.00010132, 7.6703e-06, -1.0413e-07, -9.5753e-09),
    8: (12.5078, -0.0135, 0.0081528, 0.0048913, -0.0051689, 0.0016732, -0.00024341, 1.3736e-05, 0.0, 0.0),
    9: (-99.0, 0.0068976, -0.0064749, 0.0011218, -0.00031321, 0.00018749, -4.5579e-05, 3.752e-06, 0.0, 0.0),
    10: (-4.8609, -0.031965, 0.023703, -0.013292, 0.0048948, -0.00088172, 3.9161e-05, 4.4926e-06, 0.0, 0.0),
    11: (0.3688, -0.065303, 0.029473, -0.015038, 0.0049975, -0.001227, 0.00021799, -4.0942e-05, 0.0, 0.0),
    12: (99.0, -0.023672, 0.001104, -0.005117, 0.002381, -0.00078545, 5.4572e-05, 0.0, 0.0, 0.0),
    13: (40.1951, -0.027513, 0.012762, -0.016916, 0.015059, -0.00894, 0.0031932, -0.00062635, 5.2691e-05, 0.0),
    14: (58.6743, -0.085303, 0.026308, -0.0094518, 0.0044777, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    15: (-24.1905, -0.04059, 0.0070349, -0.00056748, -0.00024521, 7.6954e-05, -9.1829e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.3619, 1.2297, 1.55),  # 1
    (10.58, 0.3953, None),
    (INF, -0.2944, None),
    (25.5605, 0.45, 1.67),
    (7.351, 0.1778, None),  # 5
    (4.0319, 1.0909, 1.55),
    (-150.0, 0.025, None),
    (13.0243, 0.6118, 1.55),
    (-66.3979, 0.025, None),
    (3.4699, 0.38, 1.67),  # 10
    (2.0217, 0.9747, None),
    (62.2936, 0.7297, 1.67),
    (-12.206, 0.5435, None),
    (-16.2312, 0.75, 1.55),
    (4.4369, 0.1576, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.543, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12287461B2/table-9")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=22.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
