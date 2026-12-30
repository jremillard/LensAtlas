"""Miniature camera lens, 4 elements, 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.51936

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.9209, 0.059287, -0.020174, 0.0042727, -0.00052417, 2.8305e-05, 0.0),
    2: (-18.3707, 0.061108, -0.036796, 0.013571, -0.0030424, 0.00037325, -1.8737e-05),
    4: (20.3667, -0.14881, 0.0056854, 0.093982, -0.98729, 1.7037, -0.89382),
    5: (7.9284, -0.081807, -0.12782, -0.14113, 0.37543, -0.39943, 0.14407),
    6: (0.0, 0.23366, -0.36276, 0.35094, -0.21112, 0.064604, -0.0075356),
    7: (-4.3338, -0.030842, 0.038916, 0.013186, 0.0044082, -0.01047, 0.0023714),
    8: (-1.3881, -0.42997, 0.24761, -0.15669, 0.076219, -0.018869, 0.0017697),
    9: (-3.0108, -0.18845, 0.096846, -0.037668, 0.0091271, -0.0011786, 6.0656e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.3355, 0.4971, 1.67),  # 1
    (-3.7769, 0.715, None),
    (INF, 0.2978, None),
    (21.3506, 0.6838, 1.55),
    (-18.3953, 0.2462, None),  # 5
    (32.29, 0.8165, 1.55),
    (-0.7676, 0.05, None),
    (1.0699, 0.35, 1.67),
    (0.4848, 0.4836, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.55, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-10")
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
lens = build(ROWS, angle=49.75)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
