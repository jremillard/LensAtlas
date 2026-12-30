"""Miniature camera lens, 7 elements, 7.52 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 2.89231

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.009203, -0.002696, -0.0002373, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.006526, 0.0001268, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.009043, -0.0001742, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.874e-05, -0.001023, -0.001017, 0.0002804, 0.0, 0.0, 0.0),
    6: (-30.56, -0.008557, -0.001214, -2.494e-05, 0.0001964, 0.0, 0.0, 0.0),
    7: (-7.657, -0.003065, 0.001216, 1.572e-05, -0.0001073, 5.115e-05, -3.527e-06, 0.0),
    8: (0.0, -0.001207, 0.002024, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.003404, 0.0008983, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.01715, -0.0008771, 6.933e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-1.075, 0.0004304, 0.0004437, -7.997e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.01416, 0.0005651, -3.859e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.0121, 0.0003585, -1.313e-05, -6.078e-08, 0.0, 0.0, 0.0),
    14: (0.0, -0.006414, 0.0001754, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -0.008982, 0.000293, -3.262e-06, -1.744e-07, 5.456e-09, 1.177e-10, -4.877e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.305, 0.526, 1.5438),  # 1
    (-16.781, 0.021, None),
    (INF, 0.203, None),
    (-6.885, 0.527, 1.5438),
    (-4.675, 0.018, None),  # 5
    (5.866, 0.409, 1.6349),
    (3.438, 0.378, None),
    (22.701, 0.675, 1.6142),
    (20.0, 1.004, None),
    (-3.416, 0.973, 1.5438),  # 10
    (-2.536, 0.02, None),
    (5.741, 1.503, 1.5438),
    (4.538, 1.124, None),
    (-45.2955, 1.118, 1.6142),
    (7.7347, 0.3, None),  # 15
    (INF, 0.21, 1.5168),
    (INF, 0.82, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11808923B2/example-7")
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
lens = build(ROWS, angle=38.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
