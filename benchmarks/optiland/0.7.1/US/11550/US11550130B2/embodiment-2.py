"""Miniature camera lens, 8 elements, 2.96 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-91.14486, 0.03223118, -0.1565256, 0.1585834, -0.1725854),
    5: (1.544104, 0.05395072, -0.01289258, 0.01964808, -0.01779371),
    8: (1.733703, 0.0326911, -0.00210947, -0.002688239, 0.0003903151),
    9: (40.6452, -0.001797208, -0.01691725, 0.01145517, -0.002249406),
    10: (41.33599, -0.001416176, -0.03321817, 0.01450439, -0.0005159378),
    11: (-9.889533, -0.08172352, 0.1155855, -0.06586687, 0.013273),
    12: (-1.936349, 0.1469856, -0.0503061, 0.01426986, -0.002578291),
    13: (-2.455257, 0.2343976, -0.09420419, -0.002997763, 0.01097607),
    14: (13.64118, -0.4997522, 0.4901576, -0.2468734, 0.04912982),
    15: (-1.996946, -0.3131254, 0.2837742, -0.08930753, 0.0103388),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.597402597, 1.0, 1.911),  # 1
    (INF, 0.248, None),
    (INF, -0.008, None),
    (5.330243181, 0.604, 1.535),
    (-1.674750392, 0.03, None),  # 5
    (INF, 2.572, 2.001),
    (INF, 0.25, None),
    (3.910517902, 0.598, 1.535),
    (13.01885817, 0.05, None),
    (10.54145897, 0.782, 1.535),  # 10
    (-2.072042239, 0.438, None),
    (-0.462939867, 0.458, 1.661),
    (-0.999163401, 0.104, None),
    (6.491685014, 0.489, 1.535),
    (-2.283209799, 0.577, None),  # 15
    (INF, 0.21, 1.517),
    (INF, 0.438, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550130B2/embodiment-2")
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
