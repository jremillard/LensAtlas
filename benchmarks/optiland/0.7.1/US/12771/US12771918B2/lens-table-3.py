"""Camera lens, 10 elements, 9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.29, 0.000362, -7.7e-05, 3e-06, -4.72e-08, 4.23e-10, -1.56e-12),
    2: (-0.511, -0.00261, -3.6e-05, 4e-06, 7.89e-08, -1.05e-08, 2.52e-10),
    7: (0.0, 0.000338, 1.1e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000284, -2.1e-05, 0.0, 0.0, 0.0, 0.0),
    10: (-0.851, 0.000278, -1.8e-05, 8.66e-08, -1.87e-08, 0.0, 0.0),
    11: (0.0, -9.4e-05, 1.9e-05, -1e-06, 0.0, 0.0, 0.0),
    12: (0.0, 1.1e-05, -3e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000554, -9e-06, 0.0, 0.0, 0.0, 0.0),
    19: (-10.0, -2e-05, 5.6e-05, -4e-06, 1.55e-07, -3.23e-09, 2.75e-11),
    20: (10.0, -0.00446, 0.000252, -1.1e-05, 3.22e-07, -5.66e-09, 4.35e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.0, 3.957, 1.537),  # 1
    (3.971, 2.339, None),
    (76.561, 2.066, 1.905),
    (11.816, 1.321, None),
    (65.274, 2.373, 1.717),  # 5
    (-11.386, 0.272, None),
    (-12.365, 2.336, 1.537),
    (-18.596, 0.424, None),
    (INF, 0.164, None),
    (13.87, 2.484, 1.537),  # 10
    (-172.983, 2.334, None),
    (18.044, 1.1, 1.537),
    (13.032, 0.415, None),
    (13.964, 2.375, 1.538),
    (-11.083, 0.603, None),  # 15
    (62.775, 4.533, 1.595),
    (-7.66, 2.312, 1.762),
    (26.055, 0.2, None),
    (17.957, 3.962, 1.537),
    (51.93, 1.783, None),  # 20
    (INF, 0.58, 1.517),
    (INF, 0.15, None),
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12771918B2/lens-table-3")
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
