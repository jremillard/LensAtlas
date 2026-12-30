"""Zoom lens for a compact camera, 9 elements, 82 to 195 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d19
    1: (4.305, 15.081, 27.6066),
    2: (18.609, 7.865, 44.7841),
    3: (27.073, 1.0, 83.0641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -4.6993e-05, 2.6232e-07, -1.028e-08, 1.4261e-10, -8.87e-13, 1.0842e-15, 6.5934e-18),
    16: (0.0, -2.6837e-05, 8.1262e-08, 3.3315e-09, -7.9489e-11, 7.763e-13, -7.4657e-16, -9.7514e-19),
    19: (0.0, -6.9557e-05, 5.3709e-07, -1.6549e-08, 2.7094e-10, -1.5055e-12, 5.274e-16, -2.3824e-17),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (37.487, 5.865, 1.6935),  # 1
        (-176.281, 0.892, None),
        (-195.347, 1.5, 1.80518),
        (102.078, d4, None),
        (INF, 1.5, None),  # 5
        (-213.618, 0.956, 1.48749),
        (33.905, 0.458, None),
        (22.311, 1.3, 1.67339),
        (27.186, 4.406, None),
        (126.75, 0.664, 1.683),  # 10
        (30.344, 5.794, 1.51728),
        (-19.071, 0.0, None),
        (INF, d13, None),
        (124.678, 0.966, 1.8075),
        (19.012, 1.979, None),  # 15
        (34.987, 2.7, 1.7569),
        (-21.241, 0.959, None),
        (-15.594, 0.9, 1.78831),
        (212.741, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-21")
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
