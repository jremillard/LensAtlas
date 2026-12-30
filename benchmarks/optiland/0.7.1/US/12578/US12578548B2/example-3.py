"""Wide-angle lens, 6 elements, 1.37 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.010165, -0.0033934, 0.00021572, 0.0, 0.0, 0.0),
    4: (0.0, 0.030894, 0.0068985, -0.0040957, 0.0, 0.0, 0.0),
    8: (0.0, 0.016471, 0.0014406, -0.00021907, 0.0, 0.0, 0.0),
    9: (0.0, -0.034606, 0.019038, -0.0027559, 0.0, 0.0, 0.0),
    10: (0.0, -0.096853, 0.010546, -0.0036652, 0.0, 0.0, 0.0),
    11: (0.0, -0.086384, 0.014204, -0.0025953, 0.0, 0.0, 0.0),
    12: (0.0, -0.053198, 0.0084119, -0.0021512, 0.00022608, -8.5593e-06, -7.1081e-06),
    13: (0.0, 0.0011557, 0.00053312, 0.00076333, -0.00024666, 5.9705e-05, -7.6087e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.868, 0.6, 1.6),  # 1
    (1.998, 1.394, None),
    (11.051, 0.6, 1.54),
    (1.685, 0.82, None),
    (-9.684, 0.749, 1.95),  # 5
    (-4.051, 0.369, None),
    (INF, 0.603, None),
    (4.754, 1.292, 1.54),
    (-2.336, 0.1, None),
    (-15.535, 0.6, 1.67),  # 10
    (2.044, 0.155, None),
    (2.221, 1.94, 1.54),
    (-2.511, 1.149, None),
    (INF, 0.3, 1.52),
    (INF, 0.622, None),  # 15
    (INF, 0.4, 1.52),
    (INF, 0.526, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12578548B2/example-3")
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
