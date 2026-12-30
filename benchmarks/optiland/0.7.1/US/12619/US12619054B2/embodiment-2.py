"""Telephoto lens with aspheric surfaces, 5 elements, 18.111 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.81108  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (13.6998, 0.00421977, -0.000927152, 0.0004179, -0.000150528, 3.38372e-05, -4.49697e-06, 3.42762e-07, -1.39866e-08, 2.36544e-10),
    2: (98.8534, -0.00307773, 0.00189629, -0.000234181, -8.09057e-05, 3.77218e-05, -6.44368e-06, 5.55724e-07, -2.4277e-08, 4.28765e-10),
    3: (-1.07251, -0.00638527, 0.00252271, -0.000464538, 9.4124e-06, 1.6725e-05, -3.79876e-06, 3.96588e-07, -2.15591e-08, 4.96722e-10),
    4: (-95.6085, 0.000949814, -0.00425574, 0.00529639, -0.00313936, 0.00101819, -0.000191193, 2.0816e-05, -1.22487e-06, 3.02636e-08),
    5: (0.0, 0.00434608, -0.00419859, 0.00538426, -0.00348467, 0.0012165, -0.000245003, 2.86759e-05, -1.82005e-06, 4.86566e-08),
    6: (0.193441, 0.00253348, -0.0013925, 0.00175119, -0.00130933, 0.000537498, -0.000126297, 1.70947e-05, -1.2306e-06, 3.61081e-08),
    7: (-12.8789, 0.00187014, -0.0173754, 0.0159847, -0.010156, 0.00430558, -0.0011917, 0.000208622, -2.09564e-05, 9.13627e-07),
    8: (-8.59624, 0.00486396, -0.0196072, 0.0211859, -0.0157909, 0.00761258, -0.0023197, 0.000431608, -4.45087e-05, 1.93286e-06),
    9: (12.7888, -0.00224669, -0.00888217, 0.0151213, -0.0131749, 0.00655831, -0.00194868, 0.000339377, -3.16866e-05, 1.20626e-06),
    10: (-2.64097, -8.7578e-05, -0.00712777, 0.0110092, -0.00913729, 0.00443527, -0.00130297, 0.000227125, -2.15905e-05, 8.6038e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.1854, 0.52, 1.535),  # 1
    (45.2495, 0.05, None),
    (3.9705, 2.48, 1.535),
    (87.0744, 0.1433, None),
    (INF, 0.7372, 1.615),  # 5
    (4.6315, 3.7779, None),
    (4.5147, 0.439, 1.535),
    (3.5031, 0.4003, None),
    (10.9363, 0.4778, 1.661),
    (30.5278, 6.0, None),  # 10
    (INF, 0.11, 1.5231),
    (INF, 1.5926, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12619054B2/embodiment-2")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS, angle=10.9)
out["ih"] = chief_ray_height(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
