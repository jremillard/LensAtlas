"""Zoom lens, 13 elements, 4.001 to 58.297 mm, f/1.42 to 3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d12, d17, d19, d21
    1: (2.82357, 0.401, 33.728, 10.618, 0.999, 7.557, 2.19),
    2: (5.99582, 21.095, 13.034, 7.177, 5.013, 7.64, 1.534),
    3: (16.0598, 32.932, 1.197, 1.195, 11.52, 7.635, 1.014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 0.0001419, -5.039e-06, 1.1656e-07, -1.4459e-09, 6.937e-12),
    9: (0.0, 3.1502e-05, -4.6522e-06, 1.1052e-07, -1.3514e-09, 6.5108e-12),
    13: (0.0, -1.1778e-05, -1.4823e-07, 3.9038e-09, -1.2515e-10, 5.4754e-13),
    14: (0.0, 1.6142e-05, -9.8514e-08, -4.7755e-09, 2.6274e-11, -2.5866e-13),
    18: (0.0, -0.00044383, 4.0371e-06, 1.3468e-07, -4.6965e-09, 6.9962e-11),
    19: (0.0, -0.00054052, -1.3916e-06, 3.0352e-07, -8.0286e-09, 1.0508e-10),
    20: (0.0, -3.4323e-05, -3.0201e-06, 2.2878e-08, -9.9332e-10, 0.0),
    21: (0.0, 0.00027302, -3.3353e-06, 7.7118e-09, -3.8748e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d21):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (76.358, 1.4, 1.85478),  # 1
        (34.099, 9.961, 1.497),
        (750.873, 0.15, None),
        (35.998, 6.007, 1.83481),
        (128.422, d5, None),  # 5
        (115.893, 0.8, 1.7725),
        (9.6, 6.946, None),
        (-19.203, 0.82, 1.85135),
        (18.055, 0.828, None),
        (28.409, 3.119, 2.00069),  # 10
        (-42.211, d11, None),
        (INF, d12, None),
        (21.462, 4.5, 1.8061),
        (-69.689, 0.1, None),
        (16.891, 2.11, 2.00069),  # 15
        (9.055, 4.952, 1.497),
        (-35.239, d17, None),
        (-29.799, 0.858, 1.51633),
        (11.466, d19, None),
        (19.994, 4.974, 1.59201),  # 20
        (-11.555, d21, None),
        (-67.886, 0.523, 1.92286),
        (9.332, 3.735, 1.90043),
        (-50.184, 4.825, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10558025B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=43.15)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
