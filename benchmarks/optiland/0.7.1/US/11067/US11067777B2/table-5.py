"""Miniature camera lens, 7 elements, 1.58 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.03863

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.6763, 0.0012501, -6.2308e-05, -1.0524e-05, 1.2716e-06, -3.565e-08),
    2: (-0.8376, -0.010663, 0.0080913, 0.00075665, -1.8033e-05, 2.1724e-05),
    3: (0.1944, -0.0037415, -0.011194, -0.0025046, -0.0031716, 0.0),
    4: (0.7958, 0.0055208, -0.01141, -0.014272, -0.00057275, 0.0),
    5: (15.3142, -0.010212, -0.023035, -0.026152, 0.0071125, 0.0),
    6: (-50.5391, 0.010128, -0.01872, -0.013517, 0.0017694, 0.0),
    8: (0.6743, -0.007569, 0.00076177, 0.0, 0.0, 0.0),
    9: (1.5449, -0.030726, 0.036967, 0.0062603, -0.0039489, 0.0),
    10: (-39.4798, -0.1337, 0.03502, -0.0083975, -0.014111, 0.0),
    11: (-11.4086, -0.072075, 0.059672, -0.017869, 0.0019601, 0.0),
    12: (-46.389, 0.00097553, 0.011269, -0.0019242, 0.00019618, 0.0),
    13: (-3.6861, -0.0012489, -0.022765, -0.0048102, 0.0018235, 0.0),
    14: (2.3846, -0.033581, -0.059279, 0.0096796, 9.7837e-05, 0.0),
    15: (0.0, -0.10381, 0.014161, -0.00090557, 0.00010405, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.284, 0.25, 1.54),  # 1
    (1.0018, 1.9759, None),
    (1.8969, 0.3309, 1.55),
    (2.9778, 0.5992, None),
    (-5.2601, 0.2503, 1.67),  # 5
    (-10.1997, 0.2799, None),
    (INF, -0.2609, None),
    (2.1097, 0.7087, 1.55),
    (-2.8477, 0.5805, None),
    (2.8367, 0.26, 1.67),  # 10
    (1.4789, 0.0734, None),
    (2.9668, 0.9722, 1.54),
    (-1.5244, 0.3585, None),
    (-4.0843, 0.25, 1.67),
    (3.4864, 0.8714, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11067777B2/table-5")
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
lens = build(ROWS, angle=63.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
