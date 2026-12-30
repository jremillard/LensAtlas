"""Miniature camera lens, 5 elements, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.017445, -0.00057196, 0.0071092, -0.015888, 0.019639, -0.014227, 0.0054979, -0.00090919, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (9476.6, -0.0275, 0.098217, -0.18841, 0.237, -0.20373, 0.11161, -0.034213, 0.0040702, 0.0001055, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (3.7155, -0.075071, 0.15984, -0.27105, 0.35424, -0.34049, 0.2311, -0.10402, 0.028156, -0.0036202, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.2186, -0.038285, 0.073619, -0.056764, -0.0022473, 0.073783, -0.083897, 0.042607, -0.0084107, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1811.2, -0.041344, -0.014302, 0.076058, -0.31622, 0.70857, -0.97425, 0.8349, -0.43534, 0.12629, -0.015541, 0.0, 0.0, 0.0, 0.0),
    6: (82.684, -0.03784, -0.015261, 0.017138, -0.014997, -0.0032108, 0.018288, -0.017268, 0.0081431, -0.0019994, 0.0002057, 0.0, 0.0, 0.0, 0.0),
    7: (171.48, -0.019805, -0.025993, 0.038134, -0.061475, 0.071234, -0.057604, 0.032183, -0.012116, 0.0029943, -0.00046488, 4.1131e-05, -1.5834e-06, 0.0, 0.0),
    8: (-0.047244, -0.016211, -0.046093, 0.12895, -0.18751, 0.17602, -0.1123, 0.049747, -0.015363, 0.0032844, -0.00047581, 4.4558e-05, -2.4342e-06, 5.8947e-08, 0.0),
    9: (4.5063, -0.14185, 0.0094881, 0.043057, -0.039239, 0.020856, -0.0075862, 0.001965, -0.00036814, 5.002e-05, -4.88e-06, 3.3303e-07, -1.5085e-08, 4.0731e-10, -4.96e-12),
    10: (-0.95485, -0.12961, 0.03229, 0.0051053, -0.0094359, 0.0047152, -0.0014208, 0.000291, -4.2139e-05, 4.3642e-06, -3.213e-07, 1.6417e-08, -5.5314e-10, 1.1047e-11, -9.9013e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.253, 1.0, 1.5444),  # 1
    (135.29, 0.054, None),
    (6.185, 0.22, 1.67),
    (2.874, 0.636, None),
    (59.117, 0.756, 1.5444),  # 5
    (-15.027, 0.497, None),
    (-35.37, 1.0, 1.5444),
    (-2.814, 0.43, None),
    (9.78, 0.86, 1.5346),
    (1.633, 0.481, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.213, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12831099B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
