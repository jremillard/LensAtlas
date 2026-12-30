"""Miniature camera lens, 6 elements, 3.397 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.21321

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.81975, -0.068183, 0.17697, -1.2436, 2.0849, -0.45942, 0.62028, -3.1551, 0.0, 0.0),
    3: (0.0, -0.10889, 0.037325, -1.5669, 3.3346, 0.079496, 1.2094, 0.00073228, 0.0, 0.0),
    4: (0.0, -0.11193, 0.017313, -1.7978, 3.5643, 1.4867, -0.56133, 0.0016763, 0.0, 0.0),
    5: (0.0, -0.04771, -0.20955, 0.36475, -1.1472, -0.71316, 0.28682, 3.8316, 0.0, 0.0),
    6: (0.37008, -0.10969, 0.15069, -0.18467, 0.060952, -0.77552, -1.6149, -1.0726, 0.0, 0.0),
    7: (-5.0103, -0.099076, -0.0059425, 0.017691, 0.033922, -0.28413, -0.23551, 0.22125, 0.0, 0.0),
    8: (-13.647, -0.1201, 0.083428, -0.98046, 1.6872, -2.4765, 2.3313, -0.69524, 0.0, 0.0),
    9: (0.0, -0.061997, -0.46101, 0.81027, -0.61382, -0.22317, 0.51697, -0.16839, 0.0, 0.0),
    10: (0.0, 0.04971, -0.291, -0.15251, 1.1695, -1.6272, 0.91207, -0.18141, 0.0, 0.0),
    11: (-5.544, 0.20808, -0.43709, 0.43621, -0.2406, 0.074497, -0.012052, 0.00078759, 0.0, 0.0),
    12: (11.319, -0.137, -0.21679, 0.29123, -0.12141, 0.0079644, 0.009899, -0.0035345, 0.0004909, -2.5482e-05),
    13: (-2.9248, -0.25357, 0.20141, -0.13571, 0.071227, -0.025905, 0.0060328, -0.00084739, 6.4919e-05, -2.0695e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1, None),  # 1
    (1.505, 0.469, 1.5439),
    (8.427, 0.114, None),
    (-37.399, 0.344, 1.5439),
    (-7.313, 0.19, None),  # 5
    (-2.482, 0.338, 1.5672),
    (-1.138, 0.081, None),
    (-1.688, 0.291, 1.6713),
    (3.726, 0.13, None),
    (3.314, 0.764, 1.6713),  # 10
    (-3.21, 0.181, None),
    (10.007, 0.551, 1.5843),
    (1.398, 0.3, None),
    (INF, 0.21, 1.5168),
    (INF, 0.38, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11402613B2/embodiment-1")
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
lens = build(ROWS, angle=43.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
