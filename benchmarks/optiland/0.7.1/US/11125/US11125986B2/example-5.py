"""US11125986B2/example-5: 26-element zoom with odd aspheres at two positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 40.6

POSITIONS = {  # focal length, F-number, d18, d27, d30, d36
    1: (28.5, 2.76, 0.602, 30.789, 8.22, 21.186),
    2: (108.299, 2.77, 57.177, 1.183, 1.001, 1.436),
}

ASPHERES = {  # A4, A5, ... A20 (K = 0)
    1: (
        3.5224447e-07, -2.9786159e-08, 5.5055783e-09, -5.2425191e-10, 3.4987434e-11,
        -1.7982906e-12, 6.927803e-14, -1.8152166e-15, 2.6607084e-17, -4.7729302e-20,
        -5.2605862e-21, 8.1671045e-23, -4.0566291e-25, 1.8336515e-30, 5.5852243e-32,
        1.7478371e-33, -2.097556e-35,
    ),
    19: (
        2.1484902e-06, 4.0787471e-08, -6.5206453e-09, -7.5116429e-11, 1.3750852e-11,
        1.8361774e-11, -1.7220163e-12, -1.4348971e-13, 2.7533588e-14, -1.3271973e-15,
        1.1281959e-17, 7.9822695e-19, -1.6732247e-20, 0, 0, 0, 0,
    ),
    32: (
        -9.6245891e-07, 0, -1.438054e-09, 0, 2.5394744e-11,
        0, -2.4737707e-13, 0, 1.4389602e-15, 0,
        -5.167694e-18, 0, 1.1221112e-20, 0, -1.3506704e-23, 0, 6.9189754e-27,
    ),
}  # fmt: skip


def rows(d18, d27, d30, d36):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 50."""
    return [
        (185.0811, 2.5, (1.8485, 43.79)),
        (49.11741, 28.57, None),
        (-70.70626, 2.5, (1.6956, 59.05)),
        (-114.31185, 0.121, None),
        (92.0497, 4.526, (1.85896, 22.73)),
        (123.65254, 3.111, None),
        (182.66405, 9.317, (1.497, 81.54)),
        (-189.53129, 0.12, None),
        (138.83666, 2.2, (1.89286, 20.36)),
        (105.26316, 15.717, None),
        (95.23876, 11.858, (1.43875, 94.66)),
        (-366.30535, 0.12, None),
        (119.03776, 2.2, (1.84666, 23.78)),
        (55.65533, 1.259, None),
        (58.16227, 13.274, (1.43875, 94.66)),
        (-448.71196, 0.12, None),
        (87.73215, 5.635, (1.92119, 23.96)),
        (338.25789, d18, None),
        (2343.50595, 2, (1.90366, 31.31)),
        (35.24312, 5.495, None),
        (-141.35313, 1.01, (1.5941, 60.47)),
        (31.79797, 2.347, (1.95375, 32.32)),
        (44.79347, 1.271, None),
        (50.99786, 5.331, (1.85025, 30.05)),
        (-93.18999, 3.405, None),
        (-31.96941, 1.001, (1.6956, 59.05)),
        (-84.24043, d27, None),
        (-75.60987, 1, (1.95375, 32.32)),
        (86.0854, 3.018, (1.89286, 20.36)),
        (-330.73913, d30, None),
        (INF, 1.052, None),
        (242.43911, 3.903, (1.95375, 32.32)),
        (-77.73478, 0.12, None),
        (48.34305, 10.581, (1.55032, 75.5)),
        (-139.34994, 1, (1.883, 40.69)),
        (94.18521, d36, None),
        (74.55414, 6.291, (1.48749, 70.24)),
        (-92.69129, 0.121, None),
        (35.31488, 8.284, (1.43875, 94.66)),
        (-407.8286, 0.011, None),
        (47.62501, 1, (1.95375, 32.32)),
        (20.83501, 9.615, (1.53172, 48.84)),
        (75.36152, 2.979, None),
        (-424.15056, 6.338, (1.59522, 67.73)),
        (-24.58228, 1, (1.963, 24.11)),
        (50.85543, 12, None),
        (105.66464, 6.94, (1.89286, 20.36)),
        (-98.23575, 0.2, None),
        (INF, 2.62, (1.51633, 64.14)),
        (INF, 39.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US11125986B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {
                "surface_type": "odd_asphere",
                "conic": 0.0,
                "coefficients": [0.0, 0.0, 0.0, *ASPHERES[i]],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 31,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
