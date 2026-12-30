"""Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (10.6697, 6.711882),
    2: (6.0156, 19.078714),
    3: (3.0198, 34.471605),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-899.7, 1.354e-05, 2.047e-07, -7.638e-09, 7.882e-11),
    2: (11.13, 8.422e-05, 5.091e-07, -1.451e-08, 1.213e-10),
    11: (-7.527, 4.368e-05, 2.725e-07, 7.977e-11, 2.741e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-253.4924, 1.3814, 1.7424),  # 1
        (23.6918, 0.8791, None),
        (50.2199, 2.5116, 1.66755),
        (-18.4561, 0.3139, None),
        (-14.2511, 1.2558, 1.80384),  # 5
        (15.5302, 3.1395, 1.57501),
        (-16.1968, 1.8837, None),
        (82.7337, 3.3907, 1.5186),
        (-11.6146, 1.507, None),
        (INF, d10, None),  # 10
        (-64.122, 3.3907, 1.7424),
        (-56.3781, 6.6557, None),
        (-9.769, 1.2558, 1.67003),
        (-33.3507, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-14")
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
