"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.575, 8.55, 35.268203),
    2: (8.269, 17.969, 35.258293),
    3: (1.5, 30.911, 35.239913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.8346e-05, -1.0323e-07, 1.0047e-09, -2.3578e-12, 6.2032e-15),
    3: (0.0, -8.5642e-05, 4.8474e-08, -3.3489e-09, -1.3053e-11, 1.9753e-14),
    4: (0.0, -8.4277e-05, 2.1387e-07, -7.4796e-09, 5.7863e-11, -2.2798e-13),
    6: (0.0, -6.3596e-06, -4.512e-08, 5.8667e-10, -3.6849e-12, 1.7484e-14),
    8: (0.0, 6.8365e-05, 7.3118e-08, -5.2986e-09, -1.1807e-12, -1.7058e-13),
    9: (0.0, 0.0001421, 3.3461e-07, 2.0657e-09, -1.6907e-11, -4.0581e-13),
    11: (0.0, 2.4421e-06, -5.3652e-08, 1.8992e-10, 1.7396e-12, -1.3502e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (208.57, 1.506, 1.765),  # 1
        (18.987, 4.402, None),
        (40.293, 4.077, 1.7552),
        (80.378, d4, None),
        (INF, 3.0, None),  # 5
        (14.279, 5.979, 1.5817),
        (-218.016, 4.311, None),
        (-68.183, 2.443, 1.84666),
        (772.189, d9, None),
        (26.286, 2.0, 1.7552),  # 10
        (22.664, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446592A/embodiment-28")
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
