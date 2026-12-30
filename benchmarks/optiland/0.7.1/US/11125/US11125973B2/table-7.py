"""Miniature camera lens, 4 elements, 3.02 mm, f/0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6311, -0.03269, 0.04752, -0.05507, 0.04047, -0.01777, 0.00399, -0.00038),
    2: (-7.371, -0.03513, 0.01375, 0.01136, -0.0111, 0.00216, 1e-05, 0.0),
    3: (-1.953, -0.05978, -0.1268, 0.1045, -0.03937, 0.00938, -0.00145, 0.00014),
    4: (0.1324, -0.00349, -0.1834, 0.08624, -0.00633, -0.00906, 0.00347, -0.00045),
    5: (92.09, 0.1474, -0.1624, 0.1325, -0.07049, 0.02075, -0.00251, -2e-05),
    6: (-99.0, -0.1387, 0.04687, 0.1168, -0.144, 0.07326, -0.01783, 0.00169),
    7: (-0.6865, -0.1245, -0.00301, -0.00373, 0.002, -0.00022, -1.2e-06, -5.7e-08),
    8: (-0.6982, 0.01949, -0.1113, 0.05649, -0.01576, 0.00252, -0.00021, 1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.0967, 0.7238, 1.5825),  # 1
    (2.0633, 0.2825, None),
    (1.4041, 0.3778, 1.5354),
    (1.7865, 0.3969, None),
    (19.0755, 0.7053, 1.5354),  # 5
    (-4.001, 0.1453, None),
    (1.2496, 0.4315, 1.5354),
    (1.4968, 0.5404, None),
    (INF, 0.3051, 1.5084),
    (INF, 0.7207, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11125973B2/table-7")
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
