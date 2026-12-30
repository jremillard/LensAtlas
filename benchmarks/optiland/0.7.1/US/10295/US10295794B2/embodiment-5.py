"""Miniature camera lens, 7 elements, 3.689 mm, f/1.905. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.93648

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.071653, -0.0015377, 0.12843, -0.5018, 1.2666, -1.9563, 1.919, -1.1416, 0.36758, -0.044114),
    3: (-1004.5, -0.097172, 0.36122, -0.94483, 2.4962, -4.944, 6.4636, -5.2603, 2.4555, -0.50797),
    4: (-28.994, -0.11109, 0.39662, -1.6298, 5.726, -13.848, 21.344, -20.171, 10.678, -2.4325),
    5: (1.3655, -0.17602, 0.065385, -0.08265, 0.27684, -0.86918, 1.0974, -0.56854, -0.035523, 0.096576),
    6: (0.0, -0.12364, -0.081861, 0.010958, 0.11, -0.29232, 0.23432, 0.028816, -0.10937, 0.044026),
    7: (-42.351, -0.02182, -0.25683, 0.51658, -1.4143, 3.26, -4.7745, 4.1509, -1.9008, 0.34932),
    8: (-4170.1, 0.044413, -0.078245, 0.03652, -0.015971, 0.01621, -0.0050289, 0.0, 0.0, 0.0),
    9: (20.879, -0.19471, 0.044555, -0.0047036, 0.004871, -0.0041565, 0.0011934, 0.0, 0.0, 0.0),
    10: (0.0, -0.19461, 0.038349, 0.0024668, 0.0060696, -0.00066161, -0.00062954, 0.0, 0.0, 0.0),
    11: (-299.31, -0.15778, 0.094563, -0.074589, 0.085343, -0.057224, 0.019966, -0.0027843, -0.00017825, 6.5587e-05),
    12: (-19.858, 0.15168, -0.3265, 0.41234, -0.35525, 0.18345, -0.054536, 0.0081963, -0.00039698, -9.4781e-06),
    13: (0.0, 0.1453, -0.050153, -0.013366, 0.0078985, -0.00049907, -0.00027487, 4.5831e-05, -2.8038e-06, 3.1957e-07),
    14: (7.5895, -0.17973, 0.12041, -0.038818, 0.0075341, -0.00084509, 5.0678e-05, -5.8387e-06, 1.2119e-07, 1.5095e-07),
    15: (-0.85347, -0.25038, 0.16197, -0.079981, 0.026598, -0.0055926, 0.00069727, -4.4422e-05, 6.6549e-07, 4.396e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.097, 0.255, 1.545),  # 1
    (INF, 0.23, 1.545),  # 2: stop
    (10.381, 0.054, None),
    (2.625, 0.305, 1.661),
    (1.925, 0.372, None),  # 5
    (-32.08, 0.224, 1.64),
    (-8.783, 0.031, None),
    (-17.662, 1.122, 1.545),
    (-8.336, 0.029, None),
    (19.581, 0.256, 1.64),  # 10
    (5.324, 0.14, None),
    (1.634, 0.526, 1.535),
    (-8.985, 0.469, None),
    (-6.438323093, 0.245, 1.704),
    (2.089290154, 0.219, None),  # 15
    (INF, 0.11, 1.704),
    (INF, 0.486, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10295794B2/embodiment-5")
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
lens = build(ROWS, angle=37.995)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
