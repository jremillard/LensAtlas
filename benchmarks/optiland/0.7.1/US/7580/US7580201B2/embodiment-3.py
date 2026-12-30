"""Zoom lens, 10 elements, 8.1 to 31.34 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d20
    1: (0.3, 16.6961, 3.915, 3.6258, 4.661634),
    2: (10.477, 6.886, 1.14, 7.296, 5.405838),
    3: (19.779, 0.8, 1.0, 15.0, 3.744978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 6.0725e-05, -2.8236e-07, 4.7037e-10, 9.4522e-13),
    6: (0.0, 2.2893e-05, 8.292e-07, -8.5921e-09, 0.0),
    11: (0.0, -0.000149, 5.9831e-07, -4.0203e-08, 7.8332e-10),
    17: (0.0, -7.7792e-05, 6.6779e-07, -1.4069e-08, 6.3954e-11),
}  # fmt: skip


def rows(d4, d9, d10, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.2249, 5.96, 1.4875),  # 1
        (-109.5612, 0.6, None),
        (-70.5909, 1.1, 1.8466),
        (-94.8783, d4, None),
        (-3516.7, 2.4, 1.5855),  # 5
        (8.2874, 5.823, None),
        (-18.1746, 2.4, 1.4875),
        (16.8287, 4.443, 1.8052),
        (-107.6307, d9, None),
        (INF, d10, None),  # 10
        (11.7692, 0.08, 1.52),
        (11.0687, 5.3, 1.5688),
        (-22.8689, 0.1, None),
        (12.4824, 4.066, 1.7432),
        (-66.7229, 0.741, 1.8466),  # 15
        (6.8443, d16, None),
        (10.2937, 4.8, 1.5247),
        (159.0927, 0.0, None),
        (INF, 2.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580201B2/embodiment-3")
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
