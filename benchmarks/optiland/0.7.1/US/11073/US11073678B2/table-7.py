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
EPD = 0.519296

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.369, 0.063895, -0.024233, 0.0057814, -0.00076857, 4.2869e-05, 0.0),
    2: (-20.0041, 0.061902, -0.040619, 0.016464, -0.0039409, 0.00050165, -2.5697e-05),
    4: (20.3667, -0.17268, 0.11029, -0.2189, -0.40444, 1.2297, -0.8324),
    5: (7.9284, -0.10403, -0.087921, -0.17452, 0.33753, -0.32644, 0.11469),
    6: (0.0, 0.21553, -0.32842, 0.3159, -0.19548, 0.061821, -0.007418),
    7: (-4.177, -0.014164, -0.01276, 0.093298, -0.052513, 0.0077806, 0.00021718),
    8: (-1.3472, -0.38102, 0.17702, -0.099093, 0.049892, -0.012889, 0.0012491),
    9: (-3.1844, -0.16447, 0.064192, -0.016176, 0.0018627, 1.8658e-05, -1.559e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.1038, 0.499, 1.67),  # 1
    (-3.6577, 0.7129, None),
    (INF, 0.2963, None),
    (20.2277, 0.6709, 1.55),
    (-65.9211, 0.2207, None),  # 5
    (20.4767, 0.8272, 1.55),
    (-0.7493, 0.05, None),
    (1.1449, 0.3527, 1.67),
    (0.5032, 0.4899, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.5703, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-7")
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
lens = build(ROWS, angle=49.74)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
