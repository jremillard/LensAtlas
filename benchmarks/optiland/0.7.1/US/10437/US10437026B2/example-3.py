"""Zoom lens, 12 elements, 18.5 to 53.6 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (29.15, 1.64, 14.15, 39.638611),
    2: (8.27, 7.65, 8.14, 53.438814),
    3: (1.45, 12.22, 3.56, 69.49456),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.242e-05, 1.02e-08, 1.0764e-10, 6.2354e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (143.864, 1.9, 1.5168),  # 1
        (16.6, 0.15, 1.5539),
        (13.845, 10.7, None),
        (-320.286, 1.4, 1.5168),
        (39.392, 0.1, None),  # 5
        (28.859, 2.8, 1.8467),
        (48.651, d7, None),
        (53.792, 1.0, 1.6889),
        (15.892, 4.0, 1.5168),
        (-81.342, 0.1, None),  # 10
        (21.43, 2.5, 1.4875),
        (-93.281, d12, None),
        (INF, 3.8, None),
        (-54.293, 1.0, 1.7725),
        (14.759, 2.1, 1.8052),  # 15
        (49.157, d16, None),
        (-120.012, 2.2, 1.7725),
        (-26.196, 0.1, None),
        (174.074, 4.3, 1.5182),
        (-15.904, 1.0, 1.8052),  # 20
        (-44.146, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437026B2/example-3")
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
print(json.dumps(out))
