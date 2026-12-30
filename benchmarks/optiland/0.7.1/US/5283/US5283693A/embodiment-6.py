"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (24.338, 49.330118),
    2: (12.853, 60.625944),
    3: (4.5, 76.1432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.0109e-05, 1.3635e-07, 1.1051e-09, 4.3942e-14, -5.1481e-14),
    2: (0.0, 8.3021e-06, 3.3585e-07, 2.998e-09, 2.6751e-11, 2.3205e-13),
    3: (0.0, -6.8916e-05, -1.2267e-07, 1.6135e-09, 1.2568e-11, 7.2978e-14),
    4: (0.0, -6.3114e-05, -8.7244e-08, 1.4728e-10, 2.0899e-12, -1.7228e-14),
    5: (0.0, -1.689e-06, 1.9098e-07, -1.1329e-09, 9.346e-12, 4.1743e-14),
    6: (0.0, 2.4647e-05, 1.2879e-07, 4.5128e-10, -1.1513e-11, 5.6075e-14),
    7: (0.0, 1.6088e-05, -1.3611e-07, -2.3345e-09, -2.692e-11, -2.9101e-13),
    8: (0.0, 5.2549e-05, 1.9383e-07, -9.1899e-10, -4.3772e-12, 1.0395e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (102.412, 1.5, 1.78831),  # 1
        (17.385, 6.0, None),
        (-398.031, 4.8, 1.75),
        (-61.602, d4, None),
        (13.648, 6.7, 1.48749),  # 5
        (-103.927, 6.2, None),
        (-22.503, 5.8, 1.8335),
        (-43.231, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-6")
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
