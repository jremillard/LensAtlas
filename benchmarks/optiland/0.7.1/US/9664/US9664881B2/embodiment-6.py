"""Miniature camera lens, 6 elements, 4.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.638, 0.0251139, -0.00363386, 0.01329, -0.00771279, 0.00197803, 0.0),
    2: (0.0, -0.0795221, 0.0437704, 0.0039349, -0.0171813, 0.00648593, 0.0),
    3: (-1.0, -0.062765, 0.00547239, 0.0933213, -0.0835396, 0.0274216, 0.0),
    4: (1.89, -0.0155203, -0.046871, 0.21966, -0.233209, 0.111887, 0.0),
    5: (0.0, -0.0815542, 0.03809, -0.0335865, 0.0228676, -0.00352597, 0.0),
    6: (-25.2, -0.112462, 0.0325719, -0.0307004, 0.0244635, -0.00469688, 0.0),
    7: (0.0, -0.0463028, 0.00425173, -0.031889, 0.0154249, -0.00217794, 0.0),
    8: (0.0, -0.00991154, -0.0205615, 0.0100582, -0.00198308, 0.000114744, 0.0),
    9: (-5.25, -0.0100596, -0.118042, 0.0851807, -0.0263969, 0.00394037, -0.000232281),
    10: (-30.0, -0.0395957, -0.0374162, 0.0203739, -0.00402267, 0.000378066, -1.47354e-05),
    11: (-76.8, -0.150707, 0.0470937, -0.00651887, 0.000441444, -1.18683e-05, -1.15281e-08),
    12: (-11.84, -0.06116, 0.0165534, -0.00266034, 0.000201267, -4.64913e-06, -9.29383e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.547, 0.71, 1.4971),  # 1
    (4.571, 0.1, None),
    (2.859, 0.25, 1.82115),
    (2.337, 0.7, None),
    (-153.142, 0.35, 1.54358),  # 5
    (-4176.0, 0.35, None),
    (8.326, 0.39, 1.54358),
    (-666.66, 0.31, None),
    (88.417, 0.46, 1.65348),
    (245.127, 0.12, None),  # 10
    (2.547, 0.38, 1.53484),
    (1.409, 0.48, None),
    (INF, 0.21, 1.5168),
    (INF, 0.39, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9664881B2/embodiment-6")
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
