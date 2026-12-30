"""Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.55, 20.32, 7.75, 7.9, 2.011475),
    2: (12.24, 8.63, 3.38, 12.27, 2.014694),
    3: (19.15, 1.72, 5.37, 10.28, 1.972776),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (7.8277, 0.0, 4.1795e-06, 2.3209e-08, -8.2195e-11, 3.5161e-13, -1.3571e-15),
    3: (31.439, 0.0, 1.4202e-05, 5.9546e-09, 4.5214e-10, -3.8174e-12, 8.4767e-15),
    8: (-0.97928, 0.0, 6.747e-05, -1.5708e-06, -4.2952e-06, 3.8301e-07, -1.0772e-08),
    10: (-0.029256, 0.0, 0.00012519, -2.9648e-06, -2.0145e-07, 1.6648e-08, 0.0),
    11: (0.20908, 0.0, -0.00056916, 5.3113e-05, -2.6243e-06, 6.5278e-08, -6.5365e-10),
    12: (-0.24576, 6.4379e-06, -0.00054909, 5.6164e-05, -2.6339e-06, 6.2752e-08, -6.1098e-10),
    13: (0.4484, 0.0, -0.00031678, 2.2999e-05, -1.3247e-06, 3.2238e-08, -3.1576e-10),
    15: (-4.0693, 0.0, 0.000461, 1.1966e-05, -1.3673e-06, 4.5413e-08, -5.604e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (50.6, 5.5, 1.5247),  # 1
        (-30.702, 1.5, 1.583),
        (79.293, 0.2, None),
        (20.392, 3.5, 1.62299),
        (-415.082, d5, None),  # 5
        (63.888, 0.55, 1.7725),
        (5.319, 2.7, None),
        (-6.987, 1.0, 1.497),
        (5.819, 2.3, 1.583),
        (-35.331, d10, None),  # 10
        (16.321, 2.55, 1.497),
        (-39.845, d12, None),
        (16.859, 3.2, 1.497),
        (-16.636, 1.5, 1.583),
        (9.744, 0.35, None),  # 15
        (12.82, 4.1, 1.58913),
        (-12.82, d17, None),
        (INF, 4.48, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
