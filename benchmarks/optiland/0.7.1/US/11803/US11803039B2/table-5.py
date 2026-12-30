"""Wide-angle lens, 6 elements, 2.278 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.11667

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-24.135, 0.10909, -0.058578, 0.027701, -0.0097532, 0.0024298, -0.00040556, 4.199e-05, -2.3227e-06, 4.6941e-08),
    3: (99.0, 0.28048, -0.23097, 0.274, -0.29018, 0.22964, -0.12132, 0.038445, -0.006531, 0.00045667),
    4: (-25.079, 0.15458, -0.34498, 0.56317, -0.82414, 0.78765, -0.4524, 0.15377, -0.028917, 0.0023444),
    5: (12.625, -0.0086339, -0.10042, 0.45509, -1.8323, 4.4772, -6.5261, 5.754, -2.8444, 0.61394),
    7: (0.0, 0.0022673, -0.039948, 0.43972, -3.4029, 13.211, -29.948, 39.078, -27.262, 7.6632),
    8: (-3.0572, -0.1232, -0.088614, 0.60005, -2.7419, 7.2726, -12.082, 11.912, -6.2848, 1.2745),
    9: (0.0, -0.22595, 0.24495, -0.92681, 1.8204, -1.8339, 0.32537, 1.1512, -1.0767, 0.30238),
    10: (-16.981, -0.11667, 0.17487, -0.47808, 0.79796, -0.84176, 0.56916, -0.23785, 0.055532, -0.0054933),
    11: (98.989, -0.014679, 0.041514, -0.048646, 0.042724, -0.027154, 0.012019, -0.0034703, 0.00056345, -3.7718e-05),
    12: (-3.8142, -0.072176, -0.0050714, 0.068354, -0.083275, 0.058632, -0.023674, 0.0053658, -0.00063768, 3.1029e-05),
    13: (-0.27514, -0.14211, 0.041886, -0.010759, 0.0024586, -0.00033854, 5.3114e-06, 4.7897e-06, -5.6151e-07, 1.9894e-08),
    14: (-4.1641, -0.057287, 0.019115, -0.0049859, 0.00089701, -0.0001054, 7.682e-06, -3.3055e-07, 7.6773e-09, -7.433e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.952, None),  # 1
    (-2.888, 0.542, 1.5444),
    (63.253, 0.662, None),
    (2.768, 0.427, 1.6153),
    (5.171, 0.321, None),  # 5
    (INF, 0.018, None),  # 6: stop
    (4.281, 0.601, 1.435),
    (-2.904, 0.316, None),
    (5.138, 0.268, 1.67),
    (3.515, 0.213, None),  # 10
    (-31.764, 1.2, 1.5444),
    (-0.952, 0.05, None),
    (2.693, 0.534, 1.5876),
    (0.81, 0.738, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.439, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803039B2/table-5")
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
