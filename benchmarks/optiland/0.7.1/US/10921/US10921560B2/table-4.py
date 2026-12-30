"""Miniature camera lens, 5 elements, 2.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.736902

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.489, -0.036729, 0.63341, -5.7592, 31.842, -110.53, 242.48, -326.72, 246.97, -80.48),
    3: (-64.745, 0.19468, -0.5489, 1.866, -5.9632, 11.579, -11.589, 0.97014, 5.3507, -2.2065),
    4: (35.2665, -0.24465, 0.49088, -6.7769, 49.422, -222.72, 608.94, -994.05, 888.18, -335.72),
    5: (-99.0, 0.021837, -1.9427, 9.7097, -28.065, 50.398, -54.872, 34.033, -10.373, 1.0164),
    6: (30.8855, 0.18383, -2.5236, 11.372, -31.307, 55.384, -62.07, 42.503, -16.233, 2.6526),
    7: (0.5694, 0.060199, -0.54389, 0.19434, 0.99185, -1.6566, 1.0544, -0.23972, 0.0, 0.0),
    8: (9.4085, 0.17648, -0.32546, -0.8113, 2.5727, -2.7849, 1.5312, -0.42391, 0.040605, 0.002578),
    9: (-3.8784, 0.0089828, 0.098804, -0.68025, 1.2111, -0.96806, 0.4165, -0.10057, 0.012879, -0.00068365),
    10: (-0.0691, 0.24202, -0.92651, 1.662, -1.7276, 1.107, -0.43749, 0.10395, -0.013659, 0.00076617),
    11: (-2.5457, -0.29784, 0.27344, -0.17542, 0.078135, -0.024402, 0.0052549, -0.00074082, 6.1135e-05, -2.2229e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.408, 0.1713, 1.55),  # 1
    (INF, 0.2934, 1.55),  # 2: stop
    (3.5668, 0.3692, None),
    (-5.7515, 0.24, 1.67),
    (13.099, 0.03, None),  # 5
    (13.0959, 0.7135, 1.55),
    (-2.5855, 0.1671, None),
    (-4.5392, 0.4702, 1.55),
    (-0.9571, 0.3755, None),
    (-1.8143, 0.3447, 1.55),  # 10
    (1.4081, 0.3859, None),
    (INF, 0.11, 1.52),
    (INF, 0.3514, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10921560B2/table-4")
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
lens = build(ROWS, angle=45.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
