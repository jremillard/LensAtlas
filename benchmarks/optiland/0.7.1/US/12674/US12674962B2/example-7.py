"""Wide-angle lens, 4 elements, 1.77 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.09  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.02116, -0.43168, 15.053, -209.78, 275.13, 25474.0, -315440.0, 1712100.0, -4529500.0, 4731200.0),
    3: (10.636, -0.26605, 5.4213, -152.01, 647.02, 16685.0, -253430.0, 1479500.0, -4042300.0, 4257400.0),
    4: (21.017, 0.32423, -28.143, 354.71, -3956.4, 39125.0, -289280.0, 1340300.0, -3350600.0, 3416100.0),
    5: (-27.71, 0.68507, -10.712, -41.79, 1600.0, -15360.0, 78650.0, -232320.0, 381050.0, -270610.0),
    6: (-7.0254, -0.85372, 49.716, -814.37, 7223.7, -38583.0, 126670.0, -250120.0, 273000.0, -126870.0),
    7: (-1.1318, -0.34661, 36.096, -453.76, 3028.4, -12003.0, 29270.0, -43128.0, 35211.0, -12229.0),
    8: (-30.832, 0.2002, -8.2065, 35.879, -84.132, 119.56, -104.81, 55.362, -16.166, 2.0053),
    9: (-4.8413, -0.77753, 0.79652, -0.091785, -0.65444, 0.0052397, 1.2353, -1.3576, 0.60451, -0.10014),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.087, None),  # 1
    (0.796, 0.243, 1.54),
    (1.912, 0.214, None),
    (8.2, 0.139, 1.67),
    (9.051, 0.167, None),  # 5
    (-1.036, 0.276, 1.54),
    (-0.537, 0.157, None),
    (1.03, 0.215, 1.54),
    (0.453, 0.513, None),
    (INF, 0.145, 1.52),  # 10
    (INF, 0.1, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12674962B2/example-7")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
