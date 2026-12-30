"""Zoom lens for a digital camera, 8 elements, 5 to 15 mm, f/2.86 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (12.025, 1.539, 1.867, 1.2036),
    2: (4.233, 7.549, 1.071, 1.2069),
    3: (1.0, 13.23, 0.7, 1.2115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00045929, -1.6445e-05, 9.7268e-08),
    4: (0.0, 0.00019952, -1.858e-05, 1.3169e-07),
    15: (0.0, 0.0023318, 5.3861e-05, 8.0431e-06),
    16: (0.0, -0.001066612, 1.0988e-05, 7.3776e-07),
    17: (0.0, 5.7518e-05, 2.5791e-06, 7.5725e-07),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (16.568, 0.8, 1.54072),  # 1
        (5.66, 3.185, None),
        (-14.604, 0.8, 1.522),
        (15.524, 0.977, None),
        (15.491, 1.5, 1.84666),  # 5
        (111.102, d6, None),
        (INF, 0.6, None),
        (12.131, 1.741, 1.7545),
        (584.092, 0.1, None),
        (6.314, 2.408, 1.7545),  # 10
        (24.913, 0.391, None),
        (34.532, 0.8, 1.84666),
        (4.307, 0.932, None),
        (4.479, 2.833, 1.522),
        (9.931, d15, None),  # 15
        (-50.0, 1.8, 1.7545),
        (-9.004, d17, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
