"""Camera lens, 7 elements, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.8441, -0.096388, 0.027647, 0.0, 0.0, 0.0),
    2: (-0.8848, -0.12504, 0.2278, 0.0, 0.0, 0.0),
    3: (0.0, -0.049214, -0.24138, 0.082005, 0.17018, 0.0),
    4: (0.0, -0.37817, 0.52581, -0.64127, 0.48083, 0.0),
    5: (-10.0, -0.47982, 1.1694, -2.7158, 1.379, 0.0),
    6: (-4.7527, 0.12319, 0.0098085, -2.0124, 2.1905, 0.0),
    7: (-2.1605, 0.5145, -0.94407, 0.83033, 0.0, 0.0),
    8: (-2.3814, -0.23039, 0.43067, -0.2181, 0.0, 0.0),
    9: (-9.7958, -0.60479, 1.2, -2.4522, 2.343, 0.0),
    10: (-6.0761, 0.039004, 0.14386, -0.34025, 0.81873, 0.0),
    11: (-5.7594, 0.019786, 0.80143, -2.1674, 2.8406, -1.5778),
    12: (-10.0, -0.00085896, 0.64411, -0.24592, -0.31166, 0.0),
    13: (-7.1232, -0.30011, 0.16941, -0.061868, 0.006383, 0.0),
    14: (-1.3158, -0.24703, 0.13387, -0.054132, 0.0065796, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7656, 0.2, 1.55),  # 1
    (0.5682, 0.8039, None),
    (-8.7139, 0.566, 1.67),
    (-10.7565, 0.03, None),
    (1.816, 0.3443, 1.67),  # 5
    (1.346, 0.03, None),
    (0.8823, 0.4475, 1.55),
    (-1.4367, 0.2246, None),
    (2.1458, 0.2, 1.67),
    (1.1898, 0.0647, None),  # 10
    (1.48, 0.2, 1.55),
    (1.4, 0.3042, None),
    (1.2682, 0.3771, 1.55),
    (1.9312, 0.3714, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.3263, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092783B2/table-4")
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
