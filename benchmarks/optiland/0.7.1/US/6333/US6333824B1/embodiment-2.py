"""Zoom lens, 5 elements, 28.64 to 67.96 mm, f/4.65 to 11.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.85044, 6.6753),
    2: (4.9896, 21.1859),
    3: (1.8, 43.77995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0015, -0.00043261, -2.1976e-05, 9.1166e-08, 1.3275e-10),
    4: (0.0005, -0.00011509, -2.3823e-05, 3.9941e-07, -2.8692e-10),
    8: (-0.0543, 0.00012482, 1.2087e-06, 6.8679e-09, -5.8816e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-101.5396, 1.0, 1.7847),  # 1
        (68.3296, 0.3, None),
        (12.8008, 1.5, 1.58423),
        (12.1942, 2.8953, None),
        (72.27, 2.8, 1.51633),  # 5
        (-8.9543, 0.8, None),
        (INF, d7, None),
        (-33.148, 2.2093, 1.57501),
        (-24.5133, 4.7605, None),
        (-8.1596, 1.2, 1.72916),  # 10
        (-25.1338, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-2")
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
