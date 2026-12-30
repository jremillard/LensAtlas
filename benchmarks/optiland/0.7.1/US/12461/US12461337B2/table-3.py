"""Wide-angle lens, 5 elements, 2.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.36638

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-11.4529, 0.054401, -0.055841, 0.092067, -0.14329, 0.13359, -0.068319, 0.014154, 0.0, 0.0),
    2: (-4.5747, 0.10295, -0.10083, 0.24369, -0.76586, 1.3269, -1.3546, 0.55573, 0.0, 0.0),
    4: (0.0, -0.070296, -1.087, 15.162, -126.84, 635.55, -1952.7, 3600.0, -3655.6, 1571.5),
    5: (1.2802, -0.022818, -0.060442, 0.30262, -0.88341, 1.8155, -2.5881, 2.3533, -1.2, 0.25945),
    6: (-90.0, -0.0012311, -0.049406, 0.17398, -0.28269, 0.25216, -0.13485, 0.042904, -0.0069843, 0.00035052),
    7: (4.76, -0.0056238, -0.023977, -0.0229, 0.12852, -0.22015, 0.19162, -0.09273, 0.024105, -0.0026391),
    8: (0.2503, 0.14239, -0.15511, 0.11938, 0.070974, -0.1923, 0.1384, -0.043778, 0.0052888, -2.0882e-05),
    9: (-1.8408, -0.18809, 0.32799, -0.50823, 0.64864, -0.55098, 0.30259, -0.10514, 0.021439, -0.0019795),
    10: (-8.6845, 0.025721, -0.16337, 0.17776, -0.11382, 0.048473, -0.013895, 0.0025087, -0.00023766, 6.9873e-06),
    11: (-0.5898, -0.084338, -0.064963, 0.088606, -0.056276, 0.021927, -0.0054619, 0.00084121, -7.2539e-05, 2.6567e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.973, 0.4283, 1.64),  # 1
    (1.8034, 0.4966, None),
    (INF, 0.1, None),
    (-5.5299, 0.85, 1.76),
    (-2.0146, 0.1221, None),  # 5
    (24.1803, 0.7219, 1.64),
    (-4.2508, 0.6504, None),
    (-1.7654, 0.4938, 1.64),
    (-3.6176, 0.2066, None),
    (1.4129, 0.9481, 1.64),  # 10
    (1.5859, 0.5671, None),
    (INF, 0.21, 1.51),
    (INF, 0.459632, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12461337B2/table-3")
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
lens = build(ROWS, angle=53.62)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
