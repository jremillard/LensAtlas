"""Zoom lens, 7 elements, 8 to 38 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d13, d19
    1: (0.61, 26.03, 4.77, 0.798802),
    2: (9.07, 12.62, 10.6, 0.796033),
    3: (12.98, 1.94, 21.49, 0.791103),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.0179e-06, -2.9658e-08, 0.0),
    10: (0.0, -0.0003038, -8.3596e-07, -3.1215e-07),
    11: (0.0, 2.8981e-05, 6.5248e-07, -2.9311e-07),
}  # fmt: skip


def rows(d2, d8, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.06, 3.5, 1.43875),  # 1
        (-83.806, d2, None),
        (146.618, 0.8, 1.883),
        (8.312, 3.48, None),
        (-17.855, 0.8, 1.7725),  # 5
        (80.497, 0.1, None),
        (19.831, 3.0, 1.69895),
        (-25.165, d8, None),
        (INF, 0.97, None),
        (7.757, 3.3, 1.497),  # 10
        (-21.931, 0.1, None),
        (11.899, 3.6, 1.92286),
        (5.512, d13, None),
        (16.43, 2.8, 1.58913),
        (INF, 6.24, None),  # 15
        (INF, 1.6, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975461B2/embodiment-2")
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
