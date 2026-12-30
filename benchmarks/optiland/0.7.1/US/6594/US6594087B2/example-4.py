"""Camera lens, 16 elements, 7.26 to 74.749 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d16, d21, d24, d29
    1: (1.0, 52.30556, 20.23714, 3.72767, 3.24286, 4.69211),
    2: (14.89793, 29.13766, 12.06038, 5.3527, 7.15116, 7.33554),
    3: (31.05521, 15.90712, 7.3835, 8.32036, 6.72019, 9.47573),
    4: (47.12742, 7.48462, 5.16625, 10.89531, 5.0631, 10.77513),
    5: (59.32091, 2.5, 1.27216, 15.89787, 5.57919, 9.15056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.0139e-05, 3.2872e-09, -1.1023e-11),
    17: (0.0, -1.7036e-05, -1.7437e-08, 4.5946e-11),
    25: (0.0, 3.4248e-06, 1.4711e-08, 4.5298e-10),
}  # fmt: skip


def rows(d6, d15, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (81.6544, 2.6, 1.84666),  # 1
        (54.5219, 0.0918, None),
        (55.1373, 6.6789, 1.60311),
        (170.0871, 0.2, None),
        (63.9518, 5.5295, 1.60311),  # 5
        (261.7938, d6, None),
        (135.9397, 1.5, 1.7725),
        (18.6691, 7.1069, None),
        (-77.9436, 1.3643, 1.7725),
        (29.3916, 3.6128, None),  # 10
        (-136.6311, 2.6052, 1.68893),
        (-93.2719, 1.2, 1.7725),
        (48.4132, 0.15, None),
        (40.2538, 5.6753, 1.68893),
        (-41.2699, d15, None),  # 15
        (INF, d16, None),
        (20.58, 3.1262, 1.497),
        (-89.364, 0.15, None),
        (221.1623, 3.2743, 1.48749),
        (-22.6962, 1.0743, 1.69895),  # 20
        (-65.3546, d21, None),
        (-44.1685, 2.2362, 1.84666),
        (-17.9114, 0.9, 1.51633),
        (19.1017, d24, None),
        (26.6661, 3.6847, 1.497),  # 25
        (-34.1574, 0.15, None),
        (52.2108, 4.2853, 1.497),
        (-14.7656, 1.2, 1.80518),
        (-55.0799, d29, None),
        (INF, 16.0, 1.51633),  # 30
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),
        (INF, 1.24, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
