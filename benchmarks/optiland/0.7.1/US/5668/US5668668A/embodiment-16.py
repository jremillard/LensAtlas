"""Zoom lens, 8 elements, 25.61 to 48.8 mm, f/4.06 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17
    1: (25.03527, 4.90539, 45.450656),
    2: (11.75045, 4.45554, 54.897538),
    3: (1.6116, 3.80098, 68.643153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4129, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (68.0036, 2.6507, 1.6935),  # 1
        (15.3447, 5.85, None),
        (36.9646, 2.3412, 1.78797),
        (24.6442, 4.4493, None),
        (23.7865, 4.0233, 1.73038),  # 5
        (42.9447, d6, None),
        (146.1275, 2.1985, 1.49782),
        (-41.3538, d8, None),
        (INF, 0.1, None),
        (22.8142, 5.0, 1.58267),  # 10
        (-43.2776, 0.9, None),
        (-25.4294, 8.0, 1.75692),
        (28.8306, 1.75, None),
        (-50.2391, 2.7159, 1.59319),
        (-17.9559, 1.1, None),  # 15
        (-65.7206, 2.0333, 1.49782),
        (-30.7708, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-16")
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
