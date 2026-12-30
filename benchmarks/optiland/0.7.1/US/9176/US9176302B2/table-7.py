"""Miniature camera lens, 5 elements, 3.632 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.91141

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.56895, 0.0078844, 0.0077456, -0.036708, 0.028799, 0.00075249, -0.14485, 0.13378),
    3: (-165.43, -0.023694, -0.059362, 0.040741, -0.057775, 0.053863, 0.053407, -0.031798),
    4: (-538.56, -0.03065, -0.070756, 0.1201, -0.067939, 0.07224, 0.011917, -0.026352),
    5: (-0.40909, -0.018926, 0.02293, 0.057662, -0.082444, 0.075386, -0.0011097, -0.018408),
    6: (-14.684, -0.0070097, -0.0045025, 0.018693, 0.0, 0.0, 0.0, 0.0),
    7: (17.11, -0.032237, -0.00036052, 0.0040023, 0.0, 0.0, 0.0, 0.0),
    8: (1.7011, 0.011772, -0.050052, 0.054622, -0.019319, 4.4733e-06, 0.00053842, 0.0019409),
    9: (-4.4497, -0.11327, 0.046664, -0.015077, 0.011005, -0.0011498, -0.00014936, -0.00030432),
    10: (5.9229, -0.12486, 0.023992, 0.00028582, -0.00049762, 6.1286e-06, 1.3083e-05, -2.5123e-06),
    11: (-6.5967, -0.06593, 0.020365, -0.0053657, 0.0007852, -4.1459e-05, -3.6754e-06, 4.5662e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.71004, 0.15, 1.5441),  # 1
    (INF, 0.45, 1.5441),  # 2: stop
    (-14.23757, 0.05, None),
    (12.56709, 0.36, 1.6355),
    (2.16674, 0.3, None),  # 5
    (15.79575, 0.64, 1.5441),
    (-5.26527, 0.445, None),
    (-1.99996, 0.35, 1.5441),
    (-0.7908, 0.05, None),
    (5.54594, 0.445, 1.5441),  # 10
    (0.77532, 0.5, None),
    (INF, 0.3, 1.5441),
    (INF, 0.505, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9176302B2/table-7")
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
lens = build(ROWS, angle=37.65)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
