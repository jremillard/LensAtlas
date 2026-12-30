"""Miniature camera lens, 4 elements, 5.379 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.19467213, 0.00104397, -0.003854587, -0.005669448, 0.0002890664, 0.000297777, 0.000814432, -0.002370325, 0.0006535388),
    3: (-17.56088, -0.01795894, -0.001358925, -0.02369394, 0.0001627643, 0.002676038, 0.001058748, -0.0005920707, 0.001101738),
    4: (-17.172179, -0.02039733, -0.009370193, -0.02309358, 0.02434239, -0.0242815, -0.01016337, 0.03150103, -0.01080972),
    5: (-12.660851, 0.02154669, -0.06617008, 0.08464524, -0.03886349, -0.01938034, 0.009984676, 0.009769729, -0.004525914),
    6: (8.0954289, 0.01314712, -0.01273391, -0.002097787, 0.0100025, -0.003485799, -0.001724749, 0.001999679, -0.000865649),
    7: (-5.6360455, -0.09713716, 0.007470039, 0.01625708, -0.003021219, -0.0008009991, 0.000468694, 0.0006049526, -9.368671e-05),
    8: (-1.0, -0.06543921, 0.003305732, -0.008892413, 0.002165296, 0.002523263, -0.0003006538, -9.120131e-05, -2.260025e-06),
    9: (-6.4996972, 0.01403482, -0.06509512, 0.03138788, -0.004396672, -0.001308382, 0.0002440012, 0.0001082018, -2.638262e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1, None),  # 1
    (3.089, 1.223, 1.51),
    (-7.354, 0.121, None),
    (25.493, 0.517, 1.614),
    (4.605, 1.078, None),  # 5
    (-7.254, 1.1, 1.51),
    (-1.258, 0.12, None),
    (INF, 0.83, 1.51),
    (1.243, 0.761, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.757, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8514503B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
