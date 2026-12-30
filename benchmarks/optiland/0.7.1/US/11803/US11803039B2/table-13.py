"""Wide-angle lens, 6 elements, 2.262 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.10882

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-54.403, 0.12149, -0.07093, 0.03405, -0.011843, 0.0028594, -0.000456, 4.4466e-05, -2.2522e-06, 3.7462e-08),
    3: (14.356, 0.24837, -0.19528, 0.17472, -0.1365, 0.082994, -0.035756, 0.0095799, -0.0013964, 8.4154e-05),
    4: (-26.164, 0.28218, -0.80568, 1.6552, -2.9456, 3.3996, -2.3608, 0.96918, -0.21882, 0.021064),
    5: (-7.5836, 0.01043, -0.15545, 0.59484, -2.3791, 5.2831, -6.8183, 5.3368, -2.3759, 0.46883),
    7: (0.0, 0.023775, -0.12672, 1.0683, -5.8781, 19.47, -39.988, 49.253, -33.269, 9.3164),
    8: (-5.5085, -0.12913, 0.06119, -0.26883, 0.85369, -2.5505, 5.3597, -7.1774, 5.377, -1.7596),
    9: (0.0, -0.333, 0.33842, -1.124, 2.6024, -4.0224, 3.7333, -1.7355, 0.16852, 0.090567),
    10: (-43.157, -0.12518, 0.069155, -0.1324, 0.26095, -0.31521, 0.24339, -0.11475, 0.029745, -0.0032363),
    11: (26.393, -0.019266, -0.0037418, 0.032973, -0.032349, 0.015337, -0.0037921, 0.00036853, 1.5126e-05, -3.6415e-06),
    12: (-3.6227, -0.08832, 0.0027678, 0.040294, -0.04404, 0.028268, -0.010493, 0.0021925, -0.00024078, 1.0855e-05),
    13: (-0.24259, -0.13893, 0.022482, 0.0073754, -0.0060695, 0.0018822, -0.00032464, 3.2431e-05, -1.7595e-06, 4.0213e-08),
    14: (-4.2576, -0.059485, 0.01843, -0.0041871, 0.00063782, -6.6414e-05, 4.626e-06, -2.0242e-07, 4.9559e-09, -5.1372e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.946, None),  # 1
    (-3.87, 0.361, 1.5444),
    (7.933, 0.93, None),
    (2.149, 0.25, 1.6153),
    (3.85, 0.405, None),  # 5
    (INF, 0.035, None),  # 6: stop
    (3.629, 0.563, 1.4705),
    (-3.215, 0.338, None),
    (7.872, 0.25, 1.67),
    (3.411, 0.182, None),  # 10
    (-23.169, 1.293, 1.5444),
    (-0.908, 0.05, None),
    (2.9, 0.55, 1.5876),
    (0.801, 0.738, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.384, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803039B2/table-13")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
