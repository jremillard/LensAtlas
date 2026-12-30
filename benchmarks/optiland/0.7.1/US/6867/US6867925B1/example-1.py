"""Zoom lens for a video or digital camera, 12 elements, 4.4 to 30 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d11, d22, d26
    1: (0.5, 38.38, 7.09, 0.003),
    2: (8.42, 14.8, 12.58, 0.0018),
    3: (18.78, 4.5, 19.26, -0.0065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (213.88, 1.9453e-06, 1.6679e-08, 9.1604e-11, -1.7483e-13),
    13: (-4.9447, 3.3006e-05, 1.508e-07, -1.3009e-08, 7.5894e-11),
}  # fmt: skip


def rows(d3, d11, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (29.262, 0.7, 1.84666),  # 1
        (20.919, 7.0, 1.6935),
        (313.159, d3, None),
        (47.144, 0.6, 1.7725),
        (8.763, 3.2, None),  # 5
        (26.248, 0.6, 1.7725),
        (11.242, 2.5, None),
        (-882.447, 0.6, 1.7725),
        (16.621, 1.3, None),
        (15.264, 2.5, 1.84666),  # 10
        (84.531, d11, None),
        (15.376, 2.0, 1.6935),
        (-73.947, 0.2, None),
        (11.626, 3.3, 1.6968),
        (-13.073, 0.6, 1.8061),  # 15
        (12.159, 1.5, None),
        (27.815, 1.0, 1.84666),
        (11.056, 0.8, None),
        (77.792, 1.8, 1.58913),
        (-15.872, 2.5, None),  # 20
        (22.825, 1.8, 1.48749),
        (-211.742, d22, None),
        (INF, 1.75, 1.5488),
        (INF, 0.2, None),
        (INF, 1.75, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867925B1/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
