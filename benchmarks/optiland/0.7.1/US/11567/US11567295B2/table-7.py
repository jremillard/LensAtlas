"""Wide-angle lens, 7 elements, 2.41 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-2.2298, 0.0015601, -0.0013179, 0.00092201, -0.00021877, 2.0293e-05, -1.5328e-07, -6.5487e-08),
    4: (18.0313, 0.043375, -0.0092028, 0.0076069, -0.0030326, 0.001322, -0.00044039, 6.049e-05),
    5: (22.7045, 0.023559, -0.017653, 0.012591, -0.0053637, 0.0010693, -0.00010997, 1.0046e-05),
    6: (-0.2698, -0.00090003, -0.0052128, 0.0069304, -0.005902, 0.0027117, -0.00063806, 6.1216e-05),
    10: (-9.461, 0.028655, -0.067797, 0.065528, -0.038034, 0.012726, -0.0023598, 0.00020667),
    11: (-9.7546, 0.023602, 0.01273, -0.033708, 0.028513, -0.012451, 0.0027135, -0.00023375),
    12: (-6.4432, -0.08804, 0.15949, -0.13384, 0.070344, -0.023009, 0.0042914, -0.0003582),
    13: (10.3776, -0.086287, 0.091947, -0.037186, 0.0062274, 0.0009267, -0.00057445, 6.6301e-05),
    14: (-34.1497, -0.073603, -0.012052, 0.027354, -0.012628, 0.0027583, -0.00028342, 1.0578e-05),
    15: (-9.6467, -0.052205, 0.0082597, 0.00015755, -0.00020585, -8.2693e-05, 2.917e-05, -2.2571e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.4746, 0.9882, 1.78),  # 1
    (3.5898, 1.8766, None),
    (-3.6288, 1.6, 1.6),
    (-8.4162, 0.3407, None),
    (13.6298, 1.6598, 1.55),  # 5
    (-3.278, 0.262, None),
    (INF, 0.03, None),
    (4.6531, 2.4508, 1.76),
    (-4.4767, 0.0478, None),
    (-5.4305, 0.4, 1.67),  # 10
    (3.4448, 0.1139, None),
    (2.8587, 0.5081, 1.55),
    (7.9605, 0.9212, None),
    (3.5609, 0.4, 1.55),
    (2.251, 0.1707, None),  # 15
    (INF, 0.21, 1.53),
    (INF, 0.5398, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11567295B2/table-7")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
