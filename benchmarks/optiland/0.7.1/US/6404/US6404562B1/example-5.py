"""Zoom lens, 5 elements, 26.2 to 38.7 mm, f/6.6 to 9.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (7.42, 7.392294),
    2: (4.84, 13.936074),
    3: (2.7, 21.953327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.5037e-12, -0.00026238, 3.4544e-06, 7.6603e-09, -8.0922e-10),
    4: (-24.505, -2.2812e-05, 2.2459e-05, -4.825e-07, 1.0829e-08),
    7: (2.1139e-12, -0.00011103, 2.0763e-05, -3.1092e-07, 4.1011e-09),
    8: (262.89, -0.00025268, 1.122e-05, -1.1891e-07, 2.442e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-732.167, 2.2, 1.525),  # 1
        (-15.761, 0.7, None),
        (-12.896, 1.3, 1.583),
        (-41.519, 2.2, None),
        (-44.449, 2.9, 1.51633),  # 5
        (-8.028, d6, None),
        (751.029, 1.5, 1.497),
        (100.0, 4.2, None),
        (-6.9, 1.5, 1.497),
        (-18.0, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
