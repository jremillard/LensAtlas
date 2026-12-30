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
EPD = 0.520124

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.1429, 0.066925, -0.027489, 0.0071919, -0.0010273, 5.9839e-05, 0.0),
    2: (-26.8144, 0.051807, -0.03669, 0.016372, -0.0042085, 0.00055814, -2.9059e-05),
    4: (20.3667, -0.19607, 0.1847, -0.10192, -1.2674, 2.7884, -1.7473),
    5: (7.9284, -0.15153, 0.063803, -0.49457, 0.74055, -0.59016, 0.18607),
    6: (0.0, 0.18882, -0.25719, 0.21884, -0.12943, 0.040084, -0.0047204),
    7: (-4.1466, -0.0489, 0.067884, 0.038017, -0.051088, 0.01676, -0.001797),
    8: (-1.4426, -0.36605, 0.19925, -0.1292, 0.05797, -0.012466, 0.0010053),
    9: (-3.2277, -0.15304, 0.060152, -0.018197, 0.0032496, -0.00031456, 1.6805e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.0368, 0.5075, 1.64),  # 1
    (-3.4988, 0.7039, None),
    (INF, 0.3057, None),
    (18.8386, 0.6511, 1.55),
    (29.4088, 0.1894, None),  # 5
    (13.9462, 0.827, 1.55),
    (-0.8184, 0.05, None),
    (1.1716, 0.3903, 1.67),
    (0.545, 0.5113, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.554, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-13")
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
lens = build(ROWS, angle=49.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
