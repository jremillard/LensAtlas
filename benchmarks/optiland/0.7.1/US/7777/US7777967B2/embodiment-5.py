"""Zoom lens, 10 elements, 5.93 to 28.13 mm, f/3.17 to 5.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d17, d19, d23
    1: (35.38, 0.98, 8.93, 3.06, 0.989315),
    2: (11.79, 2.27, 7.75, 12.5, 0.979258),
    3: (1.02, 7.25, 12.57, 27.46, 0.987802),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.72007e-06, -1.1006e-06, 2.47846e-08, -1.31155e-10),
    4: (0.0, -0.000196213, -3.10778e-06, 5.6215e-08, -5.91613e-10),
    10: (0.0, -6.31868e-05, -1.00231e-06, -2.51124e-08, 3.74086e-11),
    11: (0.0, 1.03949e-05, -6.97648e-07, -1.80996e-08, 1.84576e-10),
    13: (0.0, -8.53893e-05, 4.18576e-06, -5.2483e-07, 2.62203e-08),
    18: (0.0, -2.17581e-05, 2.53704e-07, -1.16361e-08, 1.12539e-10),
}  # fmt: skip


def rows(d6, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (16.264, 1.0, 1.7433),  # 1
        (8.239, 5.53, None),
        (531.474, 1.11, 1.768),
        (10.422, 0.95, None),
        (21.386, 2.34, 1.84666),  # 5
        (176.652, d6, None),
        (13.684, 3.84, 1.72825),
        (10.022, 3.05, 1.48749),
        (-99.91, 0.1, None),
        (10.623, 2.63, 1.58913),  # 10
        (486.189, d11, None),
        (INF, 1.5, None),
        (38.782, 0.8, 1.607),
        (7.096, 0.6, None),
        (21.381, 1.27, 1.5168),  # 15
        (45.239, 0.88, 1.835),
        (27.954, d17, None),
        (15.797, 2.67, 1.5168),
        (-58.901, d19, None),
        (INF, 0.93, 1.54892),  # 20
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7777967B2/embodiment-5")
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
