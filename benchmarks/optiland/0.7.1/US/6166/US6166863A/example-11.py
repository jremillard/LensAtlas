"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d26, d30
    1: (1.2505, 6.2635, 49.8206, 40.0191, 4.2505, 38.000499),
    2: (21.232, 10.4036, 24.5159, 10.1516, 18.7866, 54.566236),
    3: (35.1368, 11.0036, 10.0611, 2.3489, 11.0495, 70.108174),
    4: (40.0476, 14.3539, 1.75, 1.6, 4.4293, 77.479713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-10.0, 8.0005e-07, -4.431e-10, 1.0014e-12, -6.3906e-16),
    21: (0.4831, -2.9199e-06, -1.3176e-09, 3.8082e-13, -3.2978e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (138.3891, 1.5, 1.92286),  # 1
        (75.4719, 1.0, None),
        (76.2996, 11.3, 1.59318),
        (-818.7692, 0.1, None),
        (69.2981, 7.1, 1.7433),  # 5
        (262.979, d6, None),
        (854.9644, 1.2, 1.81474),
        (32.9128, 7.6, None),
        (-130.4347, 0.9, 1.8042),
        (37.5987, 5.35, 1.92286),  # 10
        (-1383.3263, d11, None),
        (-50.5204, 1.0, 1.7433),
        (93.7485, 2.6, 1.92286),
        (894.4541, d14, None),
        (INF, 0.7, None),  # 15
        (2286.6278, 3.2, 1.62041),
        (-88.1322, 0.1, None),
        (48.7611, 9.9, 1.49782),
        (-51.1368, 1.0, 1.834),
        (-1041.6389, d20, None),  # 20
        (82.4183, 8.7, 1.72),
        (-123.0703, 3.8, None),
        (69.0366, 12.0, 1.59318),
        (-52.0987, 0.1, None),
        (-104.4301, 1.85, 1.834),  # 25
        (33.8911, d26, None),
        (134.988, 4.75, 1.717),
        (-77.2825, 3.05, None),
        (-45.9111, 1.0, 1.835),
        (-71.0022, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166863A/example-11")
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
