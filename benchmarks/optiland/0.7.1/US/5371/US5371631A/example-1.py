"""Zoom lens, 9 elements, 21.003 to 34.99 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (1.0, 11.568, 3.664203),
    2: (1.372, 5.556, 13.583755),
    3: (1.163, 1.0, 26.167186),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.1957e-05, 4.4268e-08, -4.2272e-11),
    14: (0.0, 3.8032e-05, -6.6067e-08, 2.5255e-09),
    16: (0.0, -1.5073e-05, 2.7241e-08, -1.2063e-09),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (59.6804, 1.7, 1.6516),  # 1
        (11.6436, 3.278, None),
        (19.2106, 4.59, 1.69895),
        (-68.7283, 2.558, None),
        (-34.1093, 2.091, 1.7555),  # 5
        (20.9693, 2.703, 1.788),
        (-234.3802, d7, None),
        (113.9786, 1.686, 1.6968),
        (-22.5115, 0.245, None),
        (-15.8817, 1.2, 1.5927),  # 10
        (-36.6614, 1.0, None),
        (INF, 1.0, None),
        (-391.1775, 3.629, 1.6968),
        (-16.8523, d14, None),
        (-28.2063, 2.433, 1.6583),  # 15
        (-17.3606, 4.141, None),
        (-12.2378, 1.7, 1.6968),
        (-121.9003, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5371631A/example-1")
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
