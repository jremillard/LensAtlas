"""Zoom lens, 11 elements, 4.5 to 45 mm, f/1.83 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d24
    1: (0.39, 9.18, 1.84, 0.6, 1.141012),
    2: (7.53, 2.04, 0.47, 1.97, 1.113322),
    3: (9.18, 0.39, 1.76, 0.67, 1.176462),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00488, -0.000535, 5.45e-05, -1.55e-06),
    7: (0.0, 0.00541, -0.000379, 1.04e-05, 7.62e-06),
    12: (0.0, -0.00102445, -3.02335e-06, -9.48623e-08, -1.90932e-09),
    16: (0.0, 0.00213727, -0.000105519, -1.20839e-06, 1.81422e-07),
    22: (0.0, -0.00227068, 0.000286986, -4.40551e-05, 2.24236e-06),
}  # fmt: skip


def rows(d5, d10, d13, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (22.342, 0.5, 1.92288),  # 1
        (13.784, 3.84, 1.691),
        (-161.103, 0.1, None),
        (12.719, 2.29, 1.6228),
        (31.46, d5, None),  # 5
        (48.735, 0.5, 1.81474),
        (6.382, 1.08, None),
        (-5.1, 0.5, 1.883),
        (4.097, 1.27, 1.92286),
        (39.415, d10, None),  # 10
        (INF, 0.1, None),
        (6.498, 2.14, 1.58913),
        (-17.508, d13, None),
        (5.101, 0.5, 1.84666),
        (3.222, 2.2, 1.58313),  # 15
        (-12.478, d16, None),
        (9.929, 0.5, 1.8061),
        (2.506, 2.14, None),
        (INF, 1.6, 1.5168),
        (INF, 0.38, None),  # 20
        (18.963, 1.85, 1.60578),
        (-6.142, 0.1, None),
        (INF, 2.25, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191894B1/example-1")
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
