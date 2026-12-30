"""Miniature camera lens, 6 elements, 3.685 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.25451, -0.024011522, -0.011983676, -0.013651532, 0.028832384, 0.000928073, -0.005937626, -0.0108),
    2: (4.0562, -0.016513119, -0.061642031, 0.043169559, 0.015171841, -0.025138313, -0.032221618, 0.008162456),
    3: (6.9074, 0.006959994, -0.058958736, -0.041225965, 0.023709119, -0.007900665, 0.012692363, -0.061588381),
    4: (-2492.9, -0.069369231, 0.022028874, -0.13131267, 0.059302522, 0.009464364, -0.013875917, 0.000271313),
    5: (-8.9493, -0.1490426, 0.031065509, -0.025922534, -0.032706047, 0.083905269, -0.033523736, 0.001004865),
    6: (-9.5507, -0.019510518, 0.035092015, -0.13457441, 0.20279574, -0.12299676, 0.033386029, -0.004255623),
    7: (-37.371, 0.006107625, -0.014266833, 0.066758672, -0.055905598, -0.002534273, 0.0249, -0.00903),
    8: (772.12, -0.019105771, -0.080594128, 0.12576595, -0.096663828, 0.042860242, -0.00648, -0.000267),
    9: (-77.309, 0.14287852, -0.29562355, 0.39374745, -0.43846993, 0.305, -0.116, 0.0178),
    10: (-4.7333, -0.094200492, 0.21119092, -0.26282562, 0.174, -0.0652, 0.0127, -0.000978),
    11: (-11.784, -0.094200492, 0.030885137, -0.003190523, 4.97139e-05, 4.20808e-05, 1.51e-06, -9.97e-07),
    12: (-5.6793, -0.13769629, 0.015909245, -0.002684697, 0.000183, 2.8e-06, -6.45e-07, -3.27e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.508, 0.241, 1.5637),  # 1
    (3.365, 0.051, None),
    (3.083, 0.64, 1.562),
    (27.073, 0.062, None),
    (3.787, 0.227, 1.6594),  # 5
    (2.421, 0.184, None),
    (5.75, 0.532, 1.5479),
    (-38.786, 0.462, None),
    (-3.838, 0.453, 1.6583),
    (-6.384, 0.083, None),  # 10
    (1.644, 0.965, 1.7332),
    (1.381, 0.478, None),
    (INF, 0.21, 1.5168),
    (INF, 0.472, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10641995B2/embodiment-1")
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
