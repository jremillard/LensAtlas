"""Zoom lens for a digital camera, 4 elements, 3.3 to 9.4 mm, f/3.49 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.379, 0.8, 2.0001),
    2: (2.624, 2.937, 2.0003),
    3: (0.4, 6.55, 1.9995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0029913, 0.00084749, 0.00036478, -0.00016681, 5.0168e-05),
    4: (0.0, -0.0041853, 0.0024351, -0.0016835, 0.00051823, -4.9051e-05),
    8: (0.0, -0.0087194, -0.0011196, 0.00080124, -0.00041566, 3.9561e-05),
    9: (0.0, 0.0045693, -0.0064481, 0.0092357, -0.0050204, 0.0010223),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (8.963, 0.4, 1.6228),  # 1
        (1.935, 1.089, None),
        (14.624, 1.756, 1.84666),
        (458.663, d4, None),
        (INF, 0.4, None),  # 5
        (2.565, 2.14, 1.48749),
        (-6.784, 0.1, None),
        (-12.365, 2.375, 1.84666),
        (54.65, d9, None),
        (INF, 4.2, 1.54426),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-1")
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
