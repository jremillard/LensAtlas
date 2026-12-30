"""Miniature camera lens, 6 elements, 6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.4722

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0512, -0.0025364, -0.0039364, 0.0027345, 0.0034934, -0.010852, 0.0071167, -0.0016038),
    2: (99.0, -0.030673, 0.15615, -0.34769, 0.42602, -0.28387, 0.097024, -0.013437),
    3: (12.4067, -0.073737, 0.22191, -0.4466, 0.57742, -0.38852, 0.11992, -0.011886),
    4: (0.7119, -0.05333, 0.15281, -0.26685, 0.54802, -0.52024, 0.27559, -0.079626),
    6: (-0.0425, -0.083879, 0.062344, 0.13916, -0.046385, 0.10865, -0.19213, 0.091885),
    7: (0.3484, -0.087916, 0.029547, 0.30122, -0.55438, 1.0126, -0.9774, 0.37745),
    8: (-4.9183, -0.036339, -0.023364, 0.011298, 0.03573, 0.012758, -0.076196, 0.044473),
    9: (5.1373, -0.026493, -0.032959, 0.022748, -0.063558, 0.16227, -0.17478, 0.068525),
    10: (3.0765, 0.06304, -0.28189, 0.22608, -0.10131, -0.067945, 0.12036, -0.036456),
    11: (1.3869, 0.11219, -0.25843, 0.23914, -0.17643, 0.10039, -0.029222, 0.0029479),
    12: (-0.5361, -0.010485, 0.035481, -0.042913, 0.027575, -0.008914, 0.0014562, -9.755e-05),
    13: (-120.0, -0.082981, 0.060861, -0.047029, 0.024342, -0.0072754, 0.0011665, -7.7903e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6878, 0.8193, 1.55),  # 1
    (192.5594, 0.03, None),
    (6.4868, 0.21, 1.67),
    (2.1845, 0.2832, None),
    (INF, 0.0808, None),  # 5
    (2.2754, 0.21, 1.55),
    (2.1418, 0.4672, None),
    (-13.448, 0.3233, 1.65),
    (-4.735, 0.8472, None),
    (-2.5486, 0.21, 1.55),  # 10
    (-3.3962, 0.8254, None),
    (-2.846, 0.1409, 1.55),
    (-18.0095, 0.4312, None),
    (INF, 0.21, 1.52),
    (INF, 0.4314, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644649B2/table-32")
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
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
