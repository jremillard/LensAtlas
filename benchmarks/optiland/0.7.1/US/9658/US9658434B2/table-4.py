"""Miniature camera lens, 5 elements, 3.5588 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.2562, -0.0018, 0.0138, -0.1418, 0.2358, -0.2737, 0.0, 0.0),
    4: (0.0, -0.068, -0.0562, -0.1126, 0.149, -0.1375, 0.0, 0.0),
    6: (11.0564, 0.0419, 0.1154, -0.0672, 0.1424, 0.0297, 0.0, 0.0),
    7: (0.0, -0.1252, -0.0158, 0.0203, 0.0361, 0.2498, 0.0, 0.0),
    8: (0.0, 0.0086, -0.1283, 0.0612, 0.0159, 0.0467, 0.0, 0.0),
    9: (-6.0153, 0.0109, 0.0187, -0.0793, 0.0431, 0.0067, 0.0215, -0.0349),
    10: (-3.2271, 0.0118, -0.0016, 0.0396, -0.0173, -0.0032, 0.0014, -0.0001),
    11: (-42.3752, -0.2132, 0.0552, -0.0029, -0.0001, 0.0003, 0.0001, 0.0),
    12: (-7.177, -0.0829, 0.0291, -0.0087, 0.0013, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1817, None),  # 1
    (INF, -0.1817, None),
    (1.4035, 0.5953, 1.534),
    (250.8822, 0.0685, None),
    (INF, 0.23, 1.6483),  # 5
    (4.0533, 0.2583, None),
    (-8.3645, 0.4415, 1.534),
    (-2.4314, 0.1683, None),
    (-1.0835, 0.3791, 1.534),
    (-1.2204, 0.1611, None),  # 10
    (3.0, 0.8179, 1.534),
    (1.3108, 0.35, None),
    (INF, 0.21, 1.5297),
    (INF, 0.602, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9658434B2/table-4")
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
