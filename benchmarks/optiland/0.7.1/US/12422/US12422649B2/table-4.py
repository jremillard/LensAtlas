"""Camera lens, 5 elements, 16.4703 mm, f/1.9952. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.7753, -0.00026377, -5.0004e-06, 5.1806e-08, -2.3218e-09, 3.2511e-11),
    2: (-0.5435, -0.0004958, -1.1727e-05, 1.2197e-07, -5.6165e-09, 1.2706e-10),
    4: (0.0, -0.00020567, -5.1327e-06, -1.3783e-07, 1.3012e-09, -1.6459e-10),
    5: (0.0, -9.7421e-05, -2.6929e-06, -1.187e-07, 2.019e-09, -5.9585e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.4956, 3.4377, 1.59),  # 1
    (7.1244, 6.8007, None),
    (INF, 0.1, None),
    (22.1347, 5.0, 1.59),
    (-12.5192, 0.1, None),  # 5
    (11.8833, 2.8782, 1.5),
    (-21.4162, 4.8, 1.67),
    (7.057, 0.7613, None),
    (10.438, 5.29, 1.75),
    (14.3501, 0.5, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.0, None),
    (INF, 0.5, 1.52),
    (INF, 1.1323, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-4")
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
