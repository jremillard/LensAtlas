"""Miniature camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0, -0.0136, 0.02467, -0.0811, 0.09254, -0.0456, -0.0139, 0.02747, -0.0118, 0.0017),
    2: (-13.222, 0.01839, -0.091, -0.0856, 0.30551, -0.3421, 0.22925, -0.0976, 0.02376, -0.0025),
    3: (-1.2237, -0.0255, 0.01296, -0.2994, 0.64916, -0.662, 0.40893, -0.1567, 0.03316, -0.0029),
    4: (-7.0515, -0.018, 0.09424, -0.4684, 1.19648, -1.7785, 1.59837, -0.8543, 0.24924, -0.0305),
    5: (8.98852, -0.0606, 0.14701, -0.5476, 1.41458, -2.2793, 2.23564, -1.2976, 0.41058, -0.0546),
    6: (1.65557, -0.053, 0.06637, -0.1724, 0.48815, -0.9461, 1.10918, -0.7563, 0.27857, -0.0429),
    7: (-4.3409, -0.0524, -0.0067, 0.12439, -0.3711, 0.55033, -0.4701, 0.22801, -0.0561, 0.0052),
    8: (5.85886, -0.0866, 0.12995, -0.4361, 0.91566, -1.2163, 1.00858, -0.506, 0.14047, -0.0165),
    9: (-43.521, 0.08526, -0.1755, 0.22567, -0.2234, 0.15386, -0.0732, 0.02213, -0.0038, 0.00029),
    10: (-3.1047, 0.0435, -0.1427, 0.1592, -0.1109, 0.05004, -0.0153, 0.00308, -0.0004, 1.9e-05),
    11: (-16.199, 0.12636, -0.2435, 0.25714, -0.2182, 0.11759, -0.0381, 0.00724, -0.0007, 3.2e-05),
    12: (0.17584, -0.0767, 0.07339, -0.0745, 0.03369, -0.008, 0.00106, -7e-05, 2.3e-06, -1e-08),
    13: (-0.8173, -0.4272, 0.20439, -0.0489, 0.00204, 0.00211, -0.0006, 8.5e-05, -6e-06, 1.6e-07),
    14: (0.0, 0.0, 0.0, 0.0, 0.0, -0.0113, 0.00187, -0.0002, 1.1e-05, -3e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.136724381, 0.486053, 1.546),  # 1
    (2.889766837, 0.087572, None),
    (3.197028762, 0.481363, 1.546),
    (109.2678078, 0.025, None),
    (8.21648334, 0.333222, 1.679),  # 5
    (3.643026543, 0.428709, None),
    (5.149363024, 0.374385, 1.546),
    (7.983541153, 0.393693, None),
    (3.813432353, 0.4, 1.546),
    (4.85043033, 0.288816, None),  # 10
    (3.891285923, 0.4, 1.546),
    (3.082484661, 0.229858, None),
    (1.601117752, 0.493312, 1.546),
    (1.214247159, 0.218016, None),
    (INF, 0.21, 1.518),  # 15
    (INF, 0.649932, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242032B2/example-14")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
