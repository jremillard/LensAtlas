"""Zoom lens for a digital camera, 9 elements, 4.45 to 12.7 mm, f/2.6 to 2.87. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15, d17, d21
    1: (12.771, 0.9, 1.643, 1.2007),
    2: (4.939, 1.497, 4.972, 1.2024),
    3: (1.0, 1.94, 10.367, 1.2042),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00075089, -2.0026e-05, 2.7636e-07),
    4: (0.0, 0.0003681, -2.7602e-05, 8.4054e-08),
    17: (0.0, 0.00096706, 3.9808e-05, -2.8248e-06),
}  # fmt: skip


def rows(d6, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (11.204, 0.8, 1.85),  # 1
        (5.369, 3.022, None),
        (-29.266, 0.8, 1.522),
        (9.534, 1.249, None),
        (12.353, 1.5, 1.84666),  # 5
        (53.629, d6, None),
        (INF, 0.6, None),
        (10.266, 1.683, 1.7433),
        (65.992, 0.1, None),
        (6.571, 2.168, 1.78831),  # 10
        (23.153, 0.489, None),
        (82.936, 0.8, 1.84666),
        (4.577, 0.891, None),
        (6.798, 1.583, 1.7859),
        (-210.198, d15, None),  # 15
        (1733.884, 1.0, 1.84666),
        (18.608, d17, None),
        (38.411, 1.8, 1.7433),
        (-14.382, 1.5, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-5")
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
