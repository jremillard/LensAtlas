"""Wide angle projection television lens, 107.1 mm F/0.975, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1147.656  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.5682e-07, -1.4353e-10, 7.9509e-15, 3.7989e-19, -3.3331e-23, 6.1176e-26),
    2: (0.0, 6.5468e-09, -2.6508e-11, -2.5955e-14, 3.3883e-17, -9.1851e-21, 7.683e-25),
    3: (0.0, 4.8064e-07, 3.9252e-11, -1.5559e-14, 5.9662e-18, -1.0104e-21, -2.8993e-25),
    4: (0.0, 5.034e-07, -4.4114e-11, -1.7961e-16, -1.5354e-18, 5.2656e-23, -1.0394e-25),
    7: (0.0, 6.2718e-07, -3.5534e-13, -4.8748e-16, 1.4588e-17, -2.0099e-21, 3.2207e-25),
    8: (0.0, 2.704e-07, -7.3215e-12, -4.173e-15, 1.0813e-18, 1.0246e-20, -3.4198e-24),
    9: (0.0, -3.3688e-07, -8.1073e-10, 5.6792e-13, -4.2055e-16, 1.4221e-19, -1.4154e-23),
    10: (0.0, -1.9123e-07, 4.5521e-12, -3.7323e-13, 2.5629e-16, -9.3801e-20, 1.8322e-23),
    11: (0.0, -1.2889e-06, 1.7888e-09, -1.6741e-12, 9.0379e-16, -2.4907e-19, 2.7852e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (114.5811, 11.0, 1.49354),  # 1
    (216.141, 18.62874, None),
    (-127.9231, 11.0, 1.49354),
    (-111.5452, 1.4, None),
    (101.1084, 38.0, 1.51872),  # 5
    (-200.8468, 1.4, None),
    (497.9165, 10.0, 1.49354),
    (348.3251, 15.91195, None),
    (1705.8051, 9.0, 1.49354),
    (-221.4292, 34.12141, None),  # 10
    (-53.6088, 5.6, 1.49354),
    (-60.6, 12.0, 1.44),
    (INF, 15.8, 1.555),
    (-550.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296967A/example-3")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
