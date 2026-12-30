"""Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 64.302  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.543384e-08, 2.008795e-13, -5.987597e-17, -7.178408e-22),
    3: (0.0, -1.396774e-08, -1.312696e-12, -4.099589e-17, -1.20413e-21),
    5: (2.136452, 7.442417e-09, 1.30612e-13, 2.191394e-18, -3.414108e-23),
    7: (0.0, -1.396774e-08, -1.312696e-12, -4.099589e-17, -1.20413e-21),
    8: (0.3674765, -5.080134e-09, -2.169803e-13, -7.383666e-18, -2.178985e-22),
    9: (0.0, -3.096618e-09, 6.122886e-15, -3.32413e-20, -2.496687e-26),
    11: (-0.6480972, 7.109927e-10, -3.912529e-15, 3.01603e-21, -2.00902e-27),
    13: (0.0, -1.535424e-08, -4.271143e-13, -5.423533e-17, 2.156146e-21),
    14: (-0.2947254, 1.369848e-09, -1.353039e-13, 1.572367e-17, -1.209804e-21),
    15: (0.0, -1.535424e-08, -4.271143e-13, -5.423533e-17, 2.156146e-21),
    20: (0.0, -1.254255e-07, -3.68962e-12, -1.110656e-15, 1.994369e-19),
    22: (0.0, -1.374196e-07, -1.437806e-11, 3.602627e-15, -3.618777e-19),
    25: (0.0, 8.431891e-08, -2.787295e-11, -9.578735e-15, -5.255927e-18),
    26: (0.0, 7.697163e-08, 1.013236e-11, -6.851146e-15, -4.256775e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (145.868, 15.654, 1.56),  # 1
    (277.033, 421.902, None),
    (-331.764, 15.0, 1.56),
    (427.187, 37.533, None),
    (-243.163, -37.533, "mirror"),  # 5
    (427.187, -15.0, 1.56),
    (-331.764, -400.174, None),
    (-1050.59, 462.707, "mirror"),
    (1082.335, 45.592, 1.56),
    (-506.181, 419.093, None),  # 10
    (-556.173, -340.231, "mirror"),
    (890.632, -49.792, 1.56),
    (129.563, -12.279, None),
    (503.066, 12.279, "mirror"),
    (129.563, 49.792, 1.56),  # 15
    (890.632, 308.936, None),
    (INF, 34.831, None),
    (212.603, 15.0, 1.56),
    (358.696, 0.1, None),
    (154.082, 17.867, 1.56),  # 20
    (14558.55, 0.107, None),
    (233.915, 24.251, 1.56),
    (-182.46, 0.246, None),
    (102.219, 15.0, 1.56),
    (70.401, 6.731, None),  # 25
    (78.313, 40.387, 1.56),
    (-274.349, 36.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-17")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
