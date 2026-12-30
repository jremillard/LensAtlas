"""Miniature camera lens, 6 elements, 6.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.47571

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1876, 0.0061793, 0.00083612, -0.00011054, 5.4819e-06, -1.3306e-07, 1.5864e-09, -7.4564e-12),
    2: (-120.0, 0.043946, -0.049962, 0.099606, -0.10904, 0.0657, -0.020805, 0.0027351),
    3: (44.5838, -0.065244, 0.13694, -0.10304, 0.10223, -0.12113, 0.07835, -0.01981),
    4: (1.94, -0.11973, 0.27888, -0.22453, 0.1707, 0.16046, -0.42749, 0.26023),
    6: (33.1802, -0.12391, 0.41637, -0.43973, 0.41828, -0.34499, 0.14346, -0.017204),
    7: (-11.0721, -0.18418, 0.49232, -0.36984, -0.19097, 0.88618, -1.0998, 0.4714),
    8: (-20.5481, -0.099483, 0.16716, -0.08477, 0.28491, -0.53774, 0.49214, -0.19144),
    9: (93.1712, -0.11272, 0.10707, -0.12696, 0.50067, -0.89995, 0.85042, -0.32151),
    10: (7.3977, -0.20679, -0.0057253, 0.13291, -0.27657, 0.34222, -0.24632, 0.066136),
    11: (17.7885, -0.14384, 0.038333, 0.035941, -0.032789, 0.011353, -0.0020541, 0.00016561),
    12: (-1.1125, -0.039744, 0.0081031, 0.0015542, 0.00076246, -0.00052976, 8.8473e-05, -4.746e-06),
    13: (-11.6798, -0.088291, 0.020696, -0.0040525, 0.00059069, -3.9538e-05, -8.8855e-08, 8.0398e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6775, 0.9032, 1.55),  # 1
    (-10.6966, 0.03, None),
    (8.2342, 0.21, 1.67),
    (2.0234, 0.2945, None),
    (INF, 0.1049, None),  # 5
    (6.0392, 0.21, 1.55),
    (3.3781, 0.2798, None),
    (3.5351, 0.3037, 1.65),
    (12.2697, 0.7091, None),
    (-2.9927, 0.21, 1.55),  # 10
    (-5.8166, 1.2517, None),
    (-2.0323, 0.2462, 1.55),
    (-3.9253, 0.3586, None),
    (INF, 0.21, 1.52),
    (INF, 0.1783, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644649B2/table-8")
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
