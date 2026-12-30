"""Camera lens for visible and infrared light, 6 elements, 2.53 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.40556

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.554632e-05, 0.0, 0.0),
    2: (0.0, -0.001116511, 0.0, 0.0),
    3: (0.0, -0.0003281717, 7.431375e-06, 0.0),
    4: (0.0, 0.001013007, 3.5697e-05, 0.0),
    6: (0.0, -0.002319147, -2.312258e-05, 0.0),
    7: (0.0, 0.002551578, -3.432703e-06, 0.0),
    8: (0.0, 0.0005494284, -4.447697e-06, 0.0),
    9: (0.0, -0.002215066, 4.178355e-05, 0.0),
    10: (0.0, 0.002071182, -5.813936e-05, 0.0),
    11: (0.0, 0.007920742, -0.0001125644, 0.0),
    12: (0.0, -0.00286503, 6.567843e-06, -5.897881e-09),
    13: (0.0, -0.004059, -1.79e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (128.3992126, 5.031, 2.001),  # 1
    (5.496816331, 4.365, None),
    (-90.56838621, 8.0, 2.002),
    (-78.43219208, 0.367, None),
    (INF, 0.252, None),  # 5
    (-148.6875885, 3.224, 1.497),
    (-3.981801275, 0.2, None),
    (-198.1229131, 3.515, 1.497),
    (-9.91686171, 0.2, None),
    (46.02872933, 3.038, 1.497),  # 10
    (-4.923844385, 0.2, None),
    (31.97529834, 2.266, 2.002),
    (5.688582611, 0.759, None),
    (INF, 1.0, 1.517),
    (INF, 0.999, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10746973B2/embodiment-2")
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
lens = build(ROWS, angle=100.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
