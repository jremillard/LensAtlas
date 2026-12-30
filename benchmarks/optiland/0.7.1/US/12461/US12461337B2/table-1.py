"""Wide-angle lens, 5 elements, 2.75 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.36822

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-13.872, 0.046857, -0.025775, 0.014754, -0.015748, 0.0067631, -0.0017341, 0.00011275, 0.0, 0.0),
    2: (-7.1125, 0.078168, -0.074625, 0.11961, -0.27676, 0.26837, -0.14138, 0.034534, 0.0, 0.0),
    4: (0.0, -0.06615, -0.47897, 5.0662, -36.68, 159.74, -427.53, 687.33, -610.47, 230.86),
    5: (0.8424, 0.034404, -0.10874, 0.2527, -0.6816, 1.4169, -1.9268, 1.6034, -0.74507, 0.14951),
    6: (90.0, 0.012258, -0.031509, -0.011193, 0.10014, -0.14357, 0.10697, -0.045524, 0.010714, -0.0011254),
    7: (-90.0, -0.05028, 0.037251, -0.063714, 0.057012, -0.035763, 0.0113, 0.00047476, -0.0010784, 0.00014878),
    8: (0.2749, 0.10583, 0.027236, -0.15029, 0.22508, -0.13873, 0.0070084, 0.03121, -0.013008, 0.0015728),
    9: (-3.4761, -0.079232, 0.065012, -0.0093389, -0.099382, 0.20601, -0.18647, 0.08613, -0.019445, 0.0016646),
    10: (-13.8877, 0.04622, -0.1117, 0.10417, -0.05814, 0.017487, -0.0013495, -0.00081729, 0.00026136, -2.4549e-05),
    11: (-0.5984, -0.17508, 0.089296, -0.05095, 0.02318, -0.0079602, 0.0019231, -0.00030642, 2.8756e-05, -1.2039e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.4547, 0.42, 1.64),  # 1
    (2.3742, 0.5992, None),
    (INF, 0.1737, None),
    (-7.5814, 0.85, 1.76),
    (-1.8932, 0.1, None),  # 5
    (69.8641, 0.4105, 1.64),
    (9.9563, 0.761, None),
    (-1.8003, 0.4393, 1.64),
    (-1.2369, 0.1, None),
    (2.6911, 1.0832, 1.64),  # 10
    (1.5503, 0.6482, None),
    (INF, 0.21, 1.51),
    (INF, 0.461358, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12461337B2/table-1")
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
