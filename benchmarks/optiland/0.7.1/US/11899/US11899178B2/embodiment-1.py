"""Miniature camera lens, 6 elements, 8.95 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.00062388, -4.3523e-05, 2.2274e-05, -1.0937e-05, 3.3736e-06, -7.6249e-07, 1.2644e-07, -1.5266e-08, 1.3267e-09),
    3: (0.0, 0.0063655, 0.0016412, -0.0036044, 0.001768, -0.0004942, 9.1945e-05, -1.2074e-05, 1.1475e-06, -7.9437e-08),
    4: (0.0, 0.0095039, 0.00071576, -0.00087971, -0.00075844, 0.00071532, -0.00027071, 6.1682e-05, -9.4026e-06, 9.9579e-07),
    5: (0.0, 0.0091307, -0.010449, 0.023881, -0.023506, 0.012367, -0.0039659, 0.00080719, -0.00010063, 6.0212e-06),
    6: (0.0, 0.0054758, -0.012237, 0.026095, -0.025008, 0.013195, -0.0043092, 0.00090861, -0.00012188, 9.2023e-06),
    7: (0.0, -0.0035589, 0.0016577, -0.00075379, 0.00062663, -0.0005182, 0.00029372, -0.00011472, 3.1545e-05, -6.1517e-06),
    8: (0.0, -0.020915, 0.0025407, -0.001056, 0.0023417, -0.0034593, 0.0030699, -0.0018032, 0.00073208, -0.00020881),
    9: (0.0, -0.025525, 0.00079232, 0.0090279, -0.028793, 0.055399, -0.07094, 0.062453, -0.038569, 0.016839),
    10: (0.0, -0.0098748, 0.0016074, -0.013019, 0.034467, -0.059439, 0.068994, -0.056236, 0.032831, -0.013791),
    11: (0.0, -0.022533, 0.0050677, 0.00098113, -0.0091234, 0.013421, -0.011773, 0.0069848, -0.0029141, 0.00086482),
    12: (0.0, -0.095199, 0.037466, -0.01312, 0.0083415, -0.010387, 0.010913, -0.007664, 0.003624, -0.0011778),
    13: (0.0, -0.10314, 0.065606, -0.065346, 0.065795, -0.051769, 0.030104, -0.012833, 0.0040061, -0.00091181),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -2.0109, None),  # 1
    (4.7532, 2.64, 1.54),
    (16.0283, 0.03, None),
    (6.1204, 0.48, 1.68),
    (3.5243, 0.04, None),  # 5
    (3.3351, 1.88, 1.54),
    (8.9085, 0.7464, None),
    (3.5407, 0.63, 1.67),
    (2.3488, 1.3514, None),
    (9.9404, 1.02, 1.68),  # 10
    (-18.2229, 0.5915, None),
    (185.3689, 0.48, 1.68),
    (5.2262, 0.3533, None),
    (INF, 0.21, 1.52),
    (INF, 0.2673, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899178B2/embodiment-1")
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
