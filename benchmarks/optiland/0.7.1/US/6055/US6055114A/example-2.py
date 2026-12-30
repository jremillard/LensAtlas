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

POSITIONS = {  # d6, d11, d14, d20, d28, d30
    1: (1.5, 4.7922, 50.0388, 31.0173, 3.4633, 37.999744),
    2: (23.8936, 6.9315, 21.8953, 11.5624, 4.3268, 60.513941),
    3: (43.5476, 8.4315, 9.3535, 4.5146, 4.8912, 65.968748),
    4: (49.429, 11.5431, 1.75, 1.4, 4.1799, 70.948434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (10.0, 7.64647e-07, -5.49504e-10, 2.33357e-13, 1.04457e-16),
    21: (1.2669, -5.18e-06, -2.51053e-09, -9.16437e-13, -5.29344e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (190.415, 1.5, 1.84666),  # 1
        (85.9379, 1.0, None),
        (84.7483, 9.8, 1.62041),
        (-423.7788, 0.1, None),
        (69.0744, 6.0, 1.6968),  # 5
        (171.7412, d6, None),
        (393.1037, 1.2, 1.81474),
        (31.5103, 7.75, None),
        (-160.2839, 0.9, 1.835),
        (46.1305, 5.35, 1.84666),  # 10
        (-163.118, d11, None),
        (-51.0866, 1.0, 1.65844),
        (44.3577, 3.55, 1.84666),
        (167.0177, d14, None),
        (INF, 0.7, None),  # 15
        (65.6168, 4.1, 1.49782),
        (-371.0737, 0.1, None),
        (66.7445, 6.85, 1.49782),
        (-57.3842, 1.0, 1.835),
        (-904.8357, d20, None),  # 20
        (79.3307, 3.35, 1.7433),
        (-203.2664, 9.9, None),
        (86.2312, 9.05, 1.49782),
        (-40.8025, 0.1, None),
        (254.6695, 1.0, 1.80518),  # 25
        (29.2625, 7.05, None),
        (106.5051, 3.4, 1.84666),
        (-162.0625, d28, None),
        (-46.2971, 1.0, 1.835),
        (-86.4862, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6055114A/example-2")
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
