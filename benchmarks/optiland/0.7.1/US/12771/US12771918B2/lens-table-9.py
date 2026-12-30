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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.15, 0.000382, -4.2e-05, 1e-06, -7.51e-09, 2.49e-11),
    2: (-0.635, -0.00226, -4.1e-05, 4e-06, -1.02e-07, 1.21e-09),
    5: (0.0, -0.000383, 2e-06, -1.37e-07, 0.0, 0.0),
    6: (0.0, -0.000369, -4e-06, -1.44e-07, 0.0, 0.0),
    10: (0.0, -0.000176, 1.5e-05, -3.82e-07, 0.0, 0.0),
    11: (0.0, -0.000494, 3.3e-05, -1e-06, 0.0, 0.0),
    14: (0.0, -0.00115, 8.2e-05, -1e-06, 0.0, 0.0),
    15: (0.0, -0.00099, 5e-05, -1e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.0, 4.3, 1.731),  # 1
    (4.333, 1.261, None),
    (11.915, 1.878, 1.762),
    (8.221, 1.129, None),
    (22.228, 3.127, 1.639),  # 5
    (18.206, 0.683, None),
    (-54.532, 4.089, 1.816),
    (-11.44, 2.726, None),
    (INF, 1.8, None),
    (10.652, 2.618, 1.537),  # 10
    (17.378, 1.227, None),
    (14.047, 1.568, 1.538),
    (-16.089, 1.255, None),
    (-9.654, 2.353, 1.537),
    (-20.068, 0.2, None),  # 15
    (10.622, 3.187, 1.487),
    (-8.479, 1.0, 1.699),
    (14.744, 0.2, None),
    (8.111, 4.073, 1.528),
    (71.909, 1.429, None),  # 20
    (INF, 0.58, 1.517),
    (INF, 0.15, None),
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12771918B2/lens-table-9")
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
