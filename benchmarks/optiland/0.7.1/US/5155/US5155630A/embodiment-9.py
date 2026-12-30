"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.9 to 1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (34.665, 3.0, 11.4, 7.0, 7.076441),
    2: (18.01, 19.656, 9.033, 9.367, 7.074359),
    3: (2.0, 35.665, 10.713, 7.687, 7.073799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 5.986e-05, -6.5476e-08, 3.4805e-08, -9.966e-10, 9.5496e-12),
    10: (0.0, -1.056e-05, -1.0734e-06, 3.1135e-08, -4.3306e-10, 2.214e-12),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (39.683, 1.7, 1.84666),  # 1
        (23.474, 1.4, None),
        (24.829, 6.0, 1.7725),
        (921.795, d4, None),
        (-83.333, 1.0, 1.7725),  # 5
        (10.363, 3.0, None),
        (25.391, 3.5, 1.84666),
        (68.915, d8, None),
        (INF, 2.1, None),
        (148.259, 3.0, 1.7725),  # 10
        (-35.983, d11, None),
        (48.401, 1.7, 1.84666),
        (14.523, 5.5, 1.713),
        (-25.096, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-9")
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
