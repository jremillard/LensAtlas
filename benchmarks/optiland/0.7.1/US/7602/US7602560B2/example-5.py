"""Miniature camera lens, 3 elements, 2.8 mm, f/2.88. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.0163, 0.34481, 0.98533, -7.3515, 28.87, -40.085),
    2: (2.4528, 0.15684, 0.3625, 0.19929, 5.4014, -0.21887),
    3: (-30.0, -0.22804, 0.35269, -0.96642, 0.99263, -0.23848),
    4: (-7.0103, -0.45404, 0.84922, -1.0562, 0.72172, -0.20321),
    5: (-9.7283, -0.28489, 0.14383, -0.0088897, -0.012119, 0.0023934),
    6: (-1.6155, -0.18936, 0.043371, -0.013456, 0.0045319, -0.00081127),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.895, 0.58, 1.58913),  # 1
    (1.408, 0.44, None),
    (8.464, 0.51, 1.80518),
    (2.637, 0.21, None),
    (1.559, 0.82, 1.58913),  # 5
    (2.377, 0.22, None),
    (INF, 0.4, 1.51633),
    (INF, 0.163981, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7602560B2/example-5")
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
out["bf"] = focus(lens)
print(json.dumps(out))
