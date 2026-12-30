"""Zoom lens, 13 elements, 5.43 to 15.51 mm, f/2.06 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (0.807, 7.072, 8.51, 2.405, 3.11),
    2: (4.719, 3.16, 5.872, 3.852, 4.296),
    3: (7.179, 0.7, 2.324, 4.161, 7.535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0002331, 1.6311e-05, -3.4818e-07, 4.1226e-09, -2.1398e-11),
    6: (-2.3969, 0.00058727, 1.6811e-07, 1.295e-06, -5.4726e-08, 1.5063e-09),
    12: (0.14509, 0.00019895, 2.2269e-05, 9.6743e-07, -4.7256e-08, 1.0478e-09),
    13: (-0.28528, 0.00071103, 5.9298e-05, -1.8374e-07, 9.1071e-09, -6.7919e-10),
    14: (-1.6796, -4.4957e-05, 3.8567e-05, -2.1349e-06, 7.8269e-08, -1.9355e-09),
    22: (0.0, 0.00043694, -3.161e-05, -2.2817e-08, 1.0276e-08, -4.1755e-10),
    23: (0.0, 0.00086243, -8.066e-05, 9.5397e-07, -1.5346e-08, 3.8165e-10),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (22.053, 1.05, 1.84666),  # 1
        (14.445, 0.01, 1.5141),
        (14.445, 4.987, 1.8042),
        (87.677, d4, None),
        (55829.22, 0.8, 1.8208),  # 5
        (6.393, 4.066, None),
        (-7.0, 0.6, 1.6935),
        (-14.364, 0.15, None),
        (364.616, 1.458, 1.94595),
        (-26.775, d10, None),  # 10
        (INF, d11, None),
        (9.474, 1.52, 1.83441),
        (98.311, 0.548, None),
        (15.935, 0.7, 1.82115),
        (7.242, 0.01, 1.5141),  # 15
        (7.242, 3.223, 1.497),
        (-8.906, 0.15, None),
        (20.415, 0.605, 1.8061),
        (6.871, d19, None),
        (20.378, 1.974, 1.497),  # 20
        (-24.821, d21, None),
        (-65.295, 2.0, 1.53048),
        (INF, 0.978, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288853B2/example-2")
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
