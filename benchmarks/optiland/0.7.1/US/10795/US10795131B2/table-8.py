"""Miniature camera lens, 5 elements, 3.75 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.375823  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.02297, -0.0098718, 0.065064, -0.20841, 0.38724, -0.45321, 0.3049, -0.10067),
    3: (-61.879, 0.0060322, -0.19755, 0.70272, -1.512, 1.9265, -1.3248, 0.36439),
    4: (18.996, -0.034303, 0.10728, 0.018382, -0.084741, 0.063852, 0.014444, -0.022343),
    5: (37.971, -0.036353, 0.76911, -3.5927, 11.116, -19.657, 18.608, -7.3383),
    6: (57.697, -0.17015, 0.32679, -1.887, 6.2662, -11.788, 11.774, -4.838),
    7: (0.60398, -0.12621, -0.021807, 0.17842, -0.42604, 0.48579, -0.24098, 0.035833),
    8: (-8.151, -0.055297, 0.069098, -0.086865, 0.069872, -0.027921, 0.0052749, -0.00037854),
    9: (-1.0005, 0.18187, -0.14753, 0.11314, -0.049372, 0.012516, -0.0017693, 0.00010783),
    10: (-14.639, -0.066916, 0.02251, -0.003102, 0.00039483, -6.756e-05, 7.6755e-06, -3.3879e-07),
    11: (-12.593, -0.063511, 0.025643, -0.008973, 0.0019995, -0.00027737, 2.1599e-05, -6.8485e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.366, 0.42, 1.5441),  # 1
    (INF, 0.218, 1.5441),  # 2: stop
    (5.183, 0.087, None),
    (220.788, 0.224, 1.6614),
    (6.813, 0.422, None),  # 5
    (-6.738, 0.286, 2.024),
    (-8.752, 0.37, None),
    (-6.432, 0.665, 1.5441),
    (-1.068, 0.352, None),
    (-2.853, 0.338, 1.5352),  # 10
    (1.683, 0.353, None),
    (INF, 0.21, 1.5168),
    (INF, 0.528, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10795131B2/table-8")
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
lens = build(ROWS, angle=40.54)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
