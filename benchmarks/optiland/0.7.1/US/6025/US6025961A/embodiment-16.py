"""Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.47 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (10.746, 1.5, 2.000773),
    2: (4.434, 4.235, 2.001519),
    3: (0.8, 8.959, 2.003041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.001451, -5.8597e-05, 0.0, 0.0),
    3: (0.0, -0.0041168, 1.0342e-05, 2.2397e-05, 5.4609e-08),
    4: (0.0, -0.0043766, 3.0539e-05, 0.0, 0.0),
    6: (0.0, -0.00046556, 1.9107e-05, -1.2057e-06, 2.4604e-08),
    8: (0.0, 0.0035849, 0.00026291, -9.0595e-06, 6.3499e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (39.678, 1.5, 1.7725),  # 1
        (3.134, 2.0, None),
        (44.947, 1.0, 1.84666),
        (-29.207, d4, None),
        (INF, 0.2, None),  # 5
        (3.927, 5.0, 1.58913),
        (-3.366, 0.54, 1.80741),
        (-32.714, 1.55, None),
        (-12.693, 1.0, 1.48749),
        (-6.061, d10, None),  # 10
        (INF, 2.85, 1.54426),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-16")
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
