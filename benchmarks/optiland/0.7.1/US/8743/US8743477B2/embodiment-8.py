"""Miniature camera lens, 6 elements, 2.73 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-19.042, -0.046603, 0.13098, -0.13747, -1.5392, 3.7166, -2.7522),
    3: (0.45724, -0.52865, 0.78106, -1.1086, -0.051631, 0.66949, -0.34243),
    4: (-3.1155, -0.27417, 0.7658, -1.1506, -0.75379, 3.689, -3.3569),
    5: (-28.817, -0.31153, 0.3192, -0.39156, 0.29347, -0.27082, 0.044876),
    6: (-5.8749, -0.17716, -0.06929, -0.078192, -0.08146, 0.21187, -0.052461),
    7: (-27.982, 0.0055453, -0.24177, -0.010013, -0.0090262, 0.07039, -0.0063066),
    8: (-1.2151, 0.44987, -0.79829, 1.0768, -1.0118, 0.57814, -0.1366),
    9: (-0.16234, 0.14394, -0.23187, 0.3442, -0.25432, 0.10178, -0.017554),
    10: (-9.5199, -0.18347, 0.20193, -0.10937, 0.011732, 0.0070583, -0.0021035),
    11: (-3.8164, -0.039202, -0.011033, 0.107, -0.084735, 0.025549, -0.0026502),
    12: (-13.477, -0.13772, 0.04596, -0.0052988, 4.6737e-05, 1.3749e-05, 3.9169e-07),
    13: (-3.707, -0.089434, 0.031112, -0.0071786, 0.00088687, -3.9331e-05, -7.6764e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.043, None),  # 1
    (2.188, 0.22, 1.64),
    (1.557, 0.115, None),
    (1.451, 0.449, 1.53),
    (3.934, 0.175, None),  # 5
    (1.708, 0.382, 1.514),
    (7.389, 0.34, None),
    (-0.922, 0.24, 1.608),
    (-2.309, 0.04, None),
    (3.292, 0.749, 1.514),  # 10
    (-1.078, 0.035, None),
    (1.493, 0.461, 1.53),
    (0.649, 0.6, None),
    (INF, 0.2, 1.517),
    (INF, 0.325, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8743477B2/embodiment-8")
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
