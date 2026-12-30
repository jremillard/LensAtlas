"""Miniature camera lens, 6 elements, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-55.503, -0.147, 0.21937, -0.37646, 0.31324, 0.048749, -0.2604, 0.10601),
    2: (-27.532, -0.33797, 0.2125, -0.014635, 0.056901, -0.32605, 0.298, -0.088697),
    3: (-6.1613, -0.22036, -0.27491, 0.36987, 0.080348, -0.22225, -0.48561, 0.50454),
    4: (-2.4321, -0.26133, -0.24029, 0.36076, -0.053565, -0.20523, -0.013254, 0.13212),
    5: (0.5023, -0.2442, 0.10023, -0.043782, 0.020302, -0.20017, 0.23962, -0.099321),
    6: (99.395, -0.019755, 0.10023, -0.05538, 0.0089305, -0.01354, -0.043263, 0.034271),
    7: (-0.18759, -0.14763, 0.0405, 0.035562, 0.025052, -0.017954, -0.020469, 0.00050169),
    8: (3.0593, -0.18379, 0.10666, 0.0095575, 0.014726, 0.0099784, 0.0025622, -0.0063302),
    9: (7.2219, 0.014736, -0.01713, 0.023787, -0.0016426, -0.0058364, -0.0016503, 0.0020736),
    10: (-4.8837, -0.02101, 0.052892, -0.013563, -0.0035509, 0.00052658, 0.00035345, -3.0884e-05),
    11: (-4.778, -0.046853, 0.0098313, -0.0003739, -0.00012591, 2.7123e-06, 4.0169e-06, -4.3226e-07),
    12: (-3.9337, -0.040927, 0.0085791, -0.00090113, -2.5853e-05, 1.4944e-05, -8.2964e-07, -3.7494e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.181, 0.215, 1.5352),  # 1
    (2.412, 0.092, None),
    (1.379, 0.215, 1.6613),
    (1.305, 0.035, None),
    (1.393, 0.53, 1.5352),  # 5
    (-10.76, 0.595, None),
    (-1.985, 0.257, 1.6613),
    (-3.976, 0.23, None),
    (-4.047, 0.452, 1.5352),
    (-0.908, 0.049, None),  # 10
    (1.247, 0.35, 1.7015),
    (0.659, 1.38, None),
    (INF, 0.21, 1.5168),
    (INF, 0.1, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11073680B2/embodiment-1")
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
