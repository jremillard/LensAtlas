"""Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17
    1: (1.0, 11.811, 7.0, 41.418934),
    2: (6.099, 6.506, 3.0, 51.721914),
    3: (12.333, 1.5, 1.0, 57.727443),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.7409e-07, -1.3311e-09, 1.9402e-12),
    6: (0.0, -6.2856e-06, 0.0, 0.0),
    8: (0.0, -2.7796e-05, 2.9925e-08, 7.4042e-10),
    9: (0.0, -2.4344e-05, 3.1219e-08, 2.8284e-09),
    10: (0.0, -1.7966e-05, 3.1608e-08, -1.4104e-09),
    11: (0.0, -5.0795e-05, -7.0049e-08, -2.2029e-09),
    13: (0.0, -1.4991e-05, -1.5254e-07, -2.342e-10),
    15: (0.0, -3.1119e-05, 2.9796e-08, 5.6235e-10),
    16: (0.0, -6.3314e-05, -1.9189e-07, 1.7923e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (71.567, 1.2, 1.84666),  # 1
        (42.0, 5.0, 1.67),
        (125.805, 0.1, None),
        (26.527, 5.0, 1.6968),
        (77.715, d5, None),  # 5
        (45.0, 1.7, 1.7725),
        (10.494, 6.0, None),
        (1028.362, 2.5, 1.72),
        (22.712, 1.5, None),
        (32.159, 2.5, 1.84666),  # 10
        (163.091, d11, None),
        (INF, d12, None),
        (16.164, 8.0, 1.5168),
        (-13.0, 2.0, 1.65446),
        (-22.981, 1.336, None),  # 15
        (41.898, 3.83, 1.84666),
        (23.841, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-26")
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
