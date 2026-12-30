"""Miniature camera lens, 5 elements, 2.003 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.78726, 0.155463, -0.00173329, 0.0927205, -0.098807, -0.0216276, 0.20749, -0.128509),
    2: (0.0, 0.154048, 0.124746, 0.30923, -0.169113, 0.0892526, 0.625875, 1.35023),
    3: (0.0, -0.0121549, 0.276236, -0.356946, 0.145128, 3.41062, -1.28476, -4.81488),
    4: (0.0, -0.133303, -0.162327, 0.76253, 0.139438, -0.565425, -4.44073, -0.64584),
    6: (0.0, -1.13877, 1.25317, -5.60963, 6.22852, 0.361692, 3.13013, -1.58289),
    7: (-42.1804, -0.369536, 0.253696, -0.0938471, -0.0191917, 0.334054, 0.338996, -0.704954),
    8: (0.0, -0.116794, 0.073989, 0.217623, -0.105776, -0.11115, 0.0974665, -0.0160674),
    9: (-3.55858, -0.404259, 0.374833, -0.161306, 0.00878373, 0.133317, 0.065322, -0.0707647),
    10: (-7.1584, -0.206369, 0.10042, -0.00471107, -0.0223964, 0.0026127, 0.00517314, -0.00126513),
    11: (-4.15364, -0.179927, 0.0956212, -0.0478103, 0.00976658, 0.000213109, -0.000809542, 0.000237813),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.54694, 0.23, 1.544),  # 1
    (1.40693, 0.519, None),
    (1.06534, 0.433, 1.544),
    (9.21641, 0.035, None),
    (INF, 0.333, None),  # 5
    (-3.55382, 0.251, 1.614),
    (2.07094, 0.05, None),
    (4.18838, 0.957, 1.544),
    (-0.54457, 0.05, None),
    (1.42506, 0.303, 1.544),  # 10
    (0.46881, 0.443, None),
    (INF, 0.21, 1.517),
    (INF, 0.1, None),
    (INF, 0.4, 1.517),
    (INF, 0.1, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9046639B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
