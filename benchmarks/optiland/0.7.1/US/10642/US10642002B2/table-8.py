"""Miniature camera lens, 5 elements, 3.29 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.329792  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0051289, -0.0067995, 0.089402, -0.33527, 0.74046, -0.99388, 0.74649, -0.27043),
    3: (-63.972, -0.012443, -0.26282, 1.1883, -2.9082, 4.1611, -3.233, 1.0046),
    4: (-51.426, -0.078224, 0.13793, 0.028985, -0.11405, 0.12567, -0.012527, -0.06082),
    5: (31.943, -0.10516, 1.0439, -5.8688, 20.973, -42.926, 46.711, -21.065),
    6: (93.02, -0.23175, 0.49502, -3.1248, 11.859, -25.523, 29.243, -13.751),
    7: (42.217, -0.17167, -0.020204, 0.31813, -0.78688, 1.0478, -0.63209, 0.14155),
    8: (21.399, -0.082979, 0.082851, -0.13856, 0.13224, -0.060878, 0.013131, -0.0010889),
    9: (-1.1131, 0.22428, -0.2259, 0.18541, -0.09263, 0.027326, -0.0044632, 0.0003045),
    10: (-20.959, -0.083187, 0.033172, -0.0050459, 0.00071469, -0.00014755, 1.9177e-05, -9.0794e-07),
    11: (-10.288, -0.07774, 0.036833, -0.014836, 0.0037949, -0.00060256, 5.3771e-05, -1.9198e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.338, 0.326, 1.5441),  # 1
    (INF, 0.251, 1.5441),  # 2: stop
    (6.281, 0.059, None),
    (19.784, 0.225, 1.6614),
    (5.05, 0.349, None),  # 5
    (-8.248, 0.351, 1.6614),
    (-14.494, 0.32, None),
    (-12.399, 0.65, 1.5441),
    (-1.065, 0.314, None),
    (-2.641, 0.336, 1.5352),  # 10
    (1.657, 0.269, None),
    (INF, 0.21, 1.5168),
    (INF, 0.48, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10642002B2/table-8")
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
lens = build(ROWS, angle=40.76)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
