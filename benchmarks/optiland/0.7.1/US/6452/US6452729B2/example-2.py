"""Zoom lens for a digital camera, 9 elements, 4.45 to 12.7 mm, f/2.67 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d19, d21
    1: (12.829, 1.274, 1.998, 1.2007),
    2: (4.984, 5.149, 1.556, 1.2022),
    3: (1.0, 10.638, 0.7, 1.2056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00030044, -1.6934e-05, 3.014e-07),
    4: (0.0, -0.00019783, -2.4114e-05, 1.9804e-07),
    15: (0.0, 0.0016258, 4.8852e-05, 2.9045e-06),
    16: (0.0, -0.00077998, -6.2254e-05, 4.8012e-06),
    17: (0.0, 0.00046037, -6.4216e-05, 3.9644e-06),
}  # fmt: skip


def rows(d6, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (14.632, 1.2, 1.63854),  # 1
        (5.291, 3.121, None),
        (-50.614, 0.8, 1.522),
        (8.793, 1.254, None),
        (13.002, 1.5, 1.84666),  # 5
        (47.454, d6, None),
        (INF, 0.6, None),
        (9.785, 1.718, 1.7545),
        (90.532, 0.1, None),
        (6.759, 2.391, 1.7545),  # 10
        (-55.645, 0.01, None),
        (-55.645, 0.8, 1.84666),
        (6.185, 1.008, None),
        (11.519, 1.5, 1.522),
        (47.508, d15, None),  # 15
        (-50.0, 1.0, 1.522),
        (54.977, 0.5, None),
        (-37.7, 1.697, 1.7433),
        (-8.717, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-2")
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
