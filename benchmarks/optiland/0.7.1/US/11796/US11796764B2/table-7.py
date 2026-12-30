"""Telephoto lens, 7 elements, 28.865 mm, f/4.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 6.08222

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-1.0852, 0.00016347, -2.3721e-06, -1.337e-08, 8.6057e-09, -9.7167e-10, 5.5562e-11, -1.6389e-12, 2.36e-14, -1.309e-16),
    6: (0.0, 0.00086255, -0.0001943, 2.1751e-05, -1.4635e-06, 6.4959e-08, -1.8998e-09, 3.4843e-11, -3.6013e-13, 1.5914e-15),
    7: (0.0, 9.7597e-05, -0.00035319, 4.7682e-05, -3.7835e-06, 1.9564e-07, -6.4008e-09, 1.2675e-10, -1.3905e-12, 6.5273e-15),
    8: (0.0, -0.0010345, -0.00043759, 9.471e-05, -9.7916e-06, 5.5086e-07, -1.78e-08, 3.2524e-10, -3.0455e-12, 1.0652e-14),
    9: (0.0, -0.00176, -0.00058595, 0.000159, -1.6749e-05, 9.7136e-07, -3.5543e-08, 8.8492e-10, -1.444e-11, 1.1416e-13),
    10: (0.0, -0.00098128, -0.00019735, -4.1341e-05, 1.861e-05, -2.3831e-06, 1.5388e-07, -5.4672e-09, 1.0192e-10, -7.7936e-13),
    11: (0.0, -0.00077084, 0.0013482, -0.00039995, 6.0523e-05, -5.1642e-06, 2.5857e-07, -7.533e-09, 1.1817e-10, -7.7091e-13),
    12: (0.0, -0.0052463, 0.001769, -0.00022442, 1.1197e-05, 2.8352e-07, -6.4622e-08, 3.3204e-09, -7.6838e-11, 6.9013e-13),
    13: (0.0, -0.00031293, 0.0002825, 9.1893e-05, -2.7801e-05, 3.0163e-06, -1.6959e-07, 5.2626e-09, -8.5623e-11, 5.7126e-13),
    14: (0.0, 0.0039178, -0.0006277, 0.00015181, -2.3407e-05, 2.1958e-06, -1.2536e-07, 4.2268e-09, -7.7025e-11, 5.8349e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 5.5, 1.723),
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (8.641, 4.136, 1.537),  # 5
    (-17.42, 0.691, None),
    (39.627, 1.199, 1.621),
    (6.05, 0.83, None),
    (131.845, 1.917, 1.679),
    (114.648, 0.231, None),  # 10
    (-10.402, 1.074, 1.642),
    (-8.271, 0.118, None),
    (-6.041, 0.737, 1.571),
    (-6.56, 4.0, None),
    (INF, 0.0, None),  # 15
    (INF, 5.5, 1.723),
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (INF, 0.11, 1.519),
    (INF, 5.132738, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11796764B2/table-7")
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
lens = build(ROWS, angle=8.23)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
