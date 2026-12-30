"""Camera lens, 6 elements, 12.312 mm, f/2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 5.19494

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.4001, -0.0035574, -0.00024809, -0.00012552, 2.6197e-05, 4.1476e-06, -3.4002e-06, 7.189e-07, -6.9008e-08, 2.5927e-09),
    3: (-1.9552, 0.0050884, -0.00038071, -0.0002141, 5.6209e-05, -7.7899e-06, 2.9815e-07, 8.8736e-08, -1.4564e-08, 6.9566e-10),
    4: (-99.0, -0.0085688, -0.0022825, 0.0021393, -0.00095743, 0.00024655, -3.6352e-05, 2.971e-06, -1.1813e-07, 1.4694e-09),
    5: (-19.422, -0.0069784, -0.0029506, 0.0022026, -0.0008939, 0.00023996, -4.048e-05, 4.0997e-06, -2.2763e-07, 5.3317e-09),
    6: (-1.0581, 0.036713, -0.0098227, 0.0028193, -0.00060581, 0.00010959, -1.7844e-05, 2.1905e-06, -1.6122e-07, 5.1595e-09),
    7: (-105.0, 0.015815, -0.004727, 0.0012059, -0.0002064, 2.4855e-05, -2.2965e-06, 1.0643e-07, 0.0, 0.0),
    8: (-92.485, -0.017411, 0.011432, -0.0034633, 0.00070205, -8.9953e-05, 6.3927e-06, -1.8765e-07, 0.0, 0.0),
    9: (-34.351, -0.020469, 0.01193, -0.0034514, 0.00069658, -9.4953e-05, 7.7224e-06, -2.7344e-07, 0.0, 0.0),
    11: (3.7447, -0.0096295, 0.0024079, -0.00046264, 7.6337e-05, -9.2167e-06, 7.2787e-07, -3.1844e-08, 3.5195e-10, -2.6705e-20),
    12: (19.716, 0.0015377, 0.00012046, 0.00011981, -2.3543e-05, 3.4615e-06, -2.3793e-07, 4.6188e-09, 0.0, 0.0),
    13: (4.8636, -0.0035799, 0.00011253, -4.4452e-06, 2.7116e-07, -9.7174e-09, 2.5625e-10, -3.4915e-12, 0.0, 0.0),
    14: (-6.7531, -0.0021525, 0.00010434, -4.9954e-06, 2.0226e-07, -6.5265e-09, 1.5478e-10, -2.4595e-12, 2.3185e-14, -9.7287e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.263, None),  # 1
    (9.245, 0.882, 1.5444),
    (-5.95, 0.03, None),
    (13.458, 0.365, 1.64),
    (7.234, 0.187, None),  # 5
    (-6.008, 0.51, 1.5444),
    (-1207.698, 0.281, None),
    (-147.232, 0.324, 1.64),
    (24.92, 0.684, None),
    (INF, -0.097, None),  # 10: stop
    (6.953, 0.95, 1.5444),
    (-20.511, 6.2, None),
    (-16.92, 2.368, 1.5444),
    (9.972, 1.306, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11782237B2/table-9")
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
lens = build(ROWS, angle=31.04)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
