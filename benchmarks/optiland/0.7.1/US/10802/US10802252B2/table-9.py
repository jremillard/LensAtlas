"""Miniature camera lens, 6 elements, 3.799 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.73102

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.55956, -0.023081, -0.014402, 0.13019, -0.11112, 0.037801, -0.016318, -0.012842),
    3: (3.0956, -0.10322, 0.02108, 0.15063, -0.14623, -0.077946, -0.19717, 0.13174),
    4: (0.92577, -0.065238, -0.08488, 0.14076, -0.182, -0.28361, -0.065967, 0.15091),
    5: (1.1077, -0.11714, -0.094901, -0.19513, 0.057197, -0.10609, 0.045776, 0.37897),
    6: (-2.0615, -0.2475, 0.0053927, -0.14242, 0.022555, 0.1689, 0.18765, -0.21681),
    7: (-1.4112, -0.2984, 0.09995, -0.037897, 0.014817, -0.01439, -0.020116, -0.014984),
    8: (-3.6173, 0.0092852, 0.153, -0.37801, 1.1021, -1.782, 1.4319, -0.47233),
    9: (19.729, 0.012379, 0.0070266, -0.033135, 0.11658, 0.033062, -0.14468, 0.027587),
    10: (14.381, 0.0001393, -0.067903, 0.056804, -0.098105, 0.15402, -0.14499, 0.040692),
    11: (-0.61091, 0.057928, -0.034556, 0.028793, 0.051495, -0.058391, 0.024734, -0.004459),
    12: (4.8091, -0.33575, 0.20541, -0.059963, 0.011611, -0.0016366, 0.00014259, -4.745e-06),
    13: (-13.919, -0.1662, 0.077737, -0.026162, 0.0062824, -0.001048, 0.00010547, -4.6667e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2364, 0.075, 1.5352),  # 1
    (INF, 0.191, 1.5352),  # 2: stop
    (2.8373, 0.074, None),
    (2.0219, 0.23, 1.5352),
    (1.9402, 0.097, None),  # 5
    (2.1869, 0.229, 1.9591),
    (1.6756, 0.076, None),
    (1.4712, 0.385, 1.5352),
    (5.1282, 0.565, None),
    (-9.5085, 0.347, 1.5352),  # 10
    (-1.8596, 1.093, None),
    (-6.113, 0.23, 1.5352),
    (1.94, 0.152, None),
    (INF, 0.21, 1.5168),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10802252B2/table-9")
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
lens = build(ROWS, angle=38.465)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
