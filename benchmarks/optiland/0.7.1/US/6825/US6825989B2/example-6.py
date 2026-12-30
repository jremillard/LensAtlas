"""Zoom lens, 17 elements, 7.26 to 74.753 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.6999, 38.83846, 25.00055, 1.49193, 8.12406, 4.61121),
    2: (10.56611, 18.70163, 15.77754, 7.85215, 8.9971, 5.36097),
    3: (29.95684, 9.09372, 11.57455, 11.9577, 6.58794, 6.51641),
    4: (47.1401, 4.72, 7.61504, 16.03342, 5.19826, 6.38966),
    5: (57.75352, 2.59257, 1.02237, 23.12571, 5.37687, 4.90755),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 2.2129e-05, 6.5725e-10, 7.2804e-11),
    18: (0.0, -1.8979e-05, 8.796e-09, -1.5301e-10),
    26: (0.0, -1.7277e-05, 3.9898e-09, -5.5382e-11),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (141.6786, 2.6, 1.84666),  # 1
        (82.277, 0.2054, None),
        (86.0098, 6.6214, 1.497),
        (-623.7275, 0.2, None),
        (66.933, 4.9709, 1.6968),  # 5
        (242.1492, d6, None),
        (-1681.4393, 1.7, 1.7725),
        (17.8527, 8.598, None),
        (-59.5314, 0.2, 1.53508),
        (-119.6362, 1.3, 1.7725),  # 10
        (342.3608, 4.1895, None),
        (-24.2842, 1.179, 1.48749),
        (-101.868, 4.5574, 1.84666),
        (-33.5232, d14, None),
        (-17.5269, 1.3, 1.7725),  # 15
        (-20.0488, 1.0127, None),
        (INF, d17, None),
        (21.3027, 5.1829, 1.497),
        (-71.1108, 0.074, None),
        (64.9416, 1.101, 1.8061),  # 20
        (16.9316, 5.1171, 1.497),
        (-53.384, d22, None),
        (-52.6066, 0.9, 1.51633),
        (13.9038, 3.2142, 1.84666),
        (21.1652, d25, None),  # 25
        (30.4474, 5.0612, 1.497),
        (-27.3044, 0.15, None),
        (172.61, 4.5076, 1.618),
        (-16.258, 1.0, 1.84666),
        (-61.9158, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825989B2/example-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
