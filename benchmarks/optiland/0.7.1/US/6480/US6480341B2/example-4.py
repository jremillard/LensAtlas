"""Zoom lens, 9 elements, 25.1996 to 66.4955 mm, f/4.1 to 7.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d14, d18
    1: (2.6181, 2.0702, 6.1747, 7.3743),
    2: (5.9393, 1.4874, 3.0507, 17.7474),
    3: (9.2998, 0.9949, 1.6591, 26.0941),
    4: (13.0948, 0.4, 0.6, 36.3017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.8008e-05, 7.4144e-07, -7.0982e-08, 1.5777e-09),
    14: (0.0, 0.00029057, 7.6385e-08, 2.1196e-08, -2.1511e-10),
    15: (-5.0, 0.00011526, 3.1332e-06, -6.3442e-08, 3.6081e-10),
    16: (0.0, 3.8229e-05, 3.3205e-06, -4.1121e-08, 1.0853e-10),
}  # fmt: skip


def rows(d4, d8, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-348.2231, 0.9, 1.84666),  # 1
        (99.6503, 0.1, None),
        (27.0051, 2.25, 1.5168),
        (-236.9442, d4, None),
        (-22.0736, 0.8, 1.7433),  # 5
        (12.4558, 0.45, None),
        (12.6126, 1.5, 1.80518),
        (29.9444, d8, None),
        (INF, 0.85, None),
        (13.6986, 1.5, 1.76182),  # 10
        (7.8645, 4.0, 1.755),
        (41.627, 0.9, None),
        (16.2878, 3.3, 1.5168),
        (-21.2845, d14, None),
        (-28.5714, 2.6, 1.68893),  # 15
        (-24.2733, 4.45, None),
        (-9.7033, 1.0, 1.755),
        (-53.0382, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480341B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
