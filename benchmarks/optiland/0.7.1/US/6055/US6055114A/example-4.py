"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d20, d30
    1: (1.5, 6.4908, 46.896, 29.266, 38.138905),
    2: (24.5154, 10.8471, 19.3483, 10.7209, 63.407215),
    3: (46.2698, 11.8471, 8.3455, 4.3761, 71.287204),
    4: (54.0949, 12.8537, 1.75, 1.4799, 71.948045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (10.0, 4.8957e-07, -1.1938e-09, 2.0657e-12, -1.3126e-15),
    21: (-0.4296, -4.7924e-06, -2.5779e-09, -6.2679e-13, -6.4833e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (137.7212, 1.5, 1.84666),  # 1
        (79.9973, 1.0, None),
        (78.6874, 11.1, 1.59319),
        (-562.2914, 0.1, None),
        (76.4641, 5.0, 1.6516),  # 5
        (166.1102, d6, None),
        (277.8458, 1.2, 1.7945),
        (32.3112, 6.95, None),
        (-408.4269, 0.9, 1.835),
        (49.5012, 4.3, 1.84666),  # 10
        (INF, d11, None),
        (-52.3364, 1.0, 1.6516),
        (47.9742, 3.4, 1.84666),
        (186.2512, d14, None),
        (INF, 0.7, None),  # 15
        (75.418, 3.3, 1.59319),
        (INF, 0.1, None),
        (66.9041, 7.45, 1.603),
        (-49.662, 1.0, 1.834),
        (649.2389, d20, None),  # 20
        (78.1592, 3.4, 1.7433),
        (-204.6816, 9.4, None),
        (92.9839, 9.9, 1.49782),
        (-39.5173, 0.1, None),
        (208.4392, 1.0, 1.80518),  # 25
        (29.301, 6.75, None),
        (88.3424, 3.5, 1.84666),
        (-209.221, 3.85, None),
        (-44.963, 1.0, 1.8042),
        (-82.8618, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6055114A/example-4")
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
