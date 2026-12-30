"""Zoom lens, 12 elements, 5 to 57.54 mm, f/1.67 to 2.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (0.85, 23.4, 9.12, 0.93),
    2: (22.87, 1.38, 7.4, 2.65),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (0.2665952, -0.0020553727, 0.00070350589, 5.3380853e-06, -4.5570313e-07, -2.996326e-08, -5.786241e-08, 1.7540704e-08, 2.5262445e-08),
    12: (0.1645914, -0.0020385785, 0.00029974252, 6.4317051e-06, -1.1853777e-06, -5.6529088e-07, -2.5866563e-07, -2.1575259e-08, 4.1231559e-08),
    14: (-0.0396861, 0.00013711827, -8.7090908e-05, 1.6800319e-06, -1.1150609e-06, 1.1408498e-07, 4.0840574e-08, -1.5000247e-08, 1.2248868e-09),
    15: (0.0065562, 0.00022292232, 1.2285652e-05, -8.3971441e-07, 1.5379468e-06, -4.4114473e-08, -9.720322e-08, 1.8394043e-08, -8.2286094e-10),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (50.8167, 1.3, 1.84666),  # 1
        (27.2759, 6.31, 1.497),
        (-201.539, 0.1, None),
        (24.6531, 3.5, 1.7725),
        (75.9528, d5, None),  # 5
        (-9823.7033, 0.6, 1.883),
        (5.8383, 2.6, None),
        (-192.8129, 0.61, 1.90366),
        (10.439, 2.8, 1.92286),
        (-68.1109, 0.1, None),  # 10
        (38.0272, 1.1, 1.53105),
        (24.3339, d12, None),
        (INF, 1.4, None),
        (9.1243, 3.2, 1.80348),
        (114.4691, 0.18, None),  # 15
        (12.0694, 0.6, 1.84666),
        (6.8158, d17, None),
        (27.1595, 2.2, 1.50019),
        (-16.0478, 0.7, None),
        (-9.4286, 0.55, 1.92),  # 20
        (-15.7593, 0.1, None),
        (297.3325, 1.8, 1.58337),
        (-13.0693, d23, None),
        (INF, 12.8, 1.70155),
        (INF, 3.55, 1.5168),  # 25
        (INF, 1.31, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8670186B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
