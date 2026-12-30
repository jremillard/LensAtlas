"""Miniature camera lens, 5 elements, 4.40 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3
    1: (0.2,),
    2: (0.282,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.4227, 0.191584, -0.234673, 0.188246, -0.177754, 0.263695, -0.218328),
    3: (-1.0, -0.0232165, 0.0343574, -0.243391, 0.38967, -0.201824, -0.0561745),
    4: (19.7618, 0.0291488, -0.0866789, 0.312916, -0.891055, 1.274, -0.678225),
    5: (25.4719, 0.0256688, -0.0644951, 0.12541, -0.32376, 0.376869, -0.16067),
    6: (-30.4936, -0.0881856, -0.169095, 0.399047, -0.454874, 0.181119, 0.0),
    7: (0.0, -0.099307, -0.10118, 0.126019, -0.0645055, 0.0192577, 0.0),
    8: (3.28243, 0.0232026, 0.0415662, -0.208361, 0.312178, -0.169602, 0.0327036),
    9: (-3.71673, -0.0927984, 0.132959, -0.114528, 0.0669665, -0.01758, 0.00139855),
    10: (-66.1341, -0.0155393, -0.0292895, 0.0122422, -0.000775596, -0.000207881, 2.30582e-05),
    11: (-9.77742, -0.0451794, 0.0123446, -0.00569898, 0.00153689, -0.00021161, 1.13274e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, -0.114, None),  # 1
        (2.04652, 0.725, 1.544),
        (-7.455006, d3, None),
        (-9.950006, 0.579, 1.634),
        (5.603143, 0.505, None),  # 5
        (-12.307808, 0.28, 1.634),
        (-18.895367, 0.157, None),
        (-2.865453, 0.559, 1.544),
        (-1.029227, 0.351, None),
        (-4.709997, 0.586, 1.53),  # 10
        (1.723928, 0.7, None),
        (INF, 0.3, 1.516),
        (INF, 0.349, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369029B2/example-8")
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
print(json.dumps(out))
