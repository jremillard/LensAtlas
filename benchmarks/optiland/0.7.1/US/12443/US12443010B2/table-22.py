"""Wide-angle lens, 7 elements, 2.484 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (100.0, 0.0010398, -1.9738e-05, 6.9556e-07, -2.4897e-08, 3.3278e-10),
    4: (-1.8257, 0.005368, 0.00010405, 2.341e-05, -9.5314e-07, 2.3354e-07),
    5: (2.1739, -0.0026553, 0.00023112, 5.1904e-06, -2.0496e-06, 4.346e-07),
    6: (0.295, -0.0032079, 0.00026614, -2.9186e-05, 3.7586e-06, -1.9287e-07),
    10: (-75.42, -0.0056252, 0.0013515, -0.00044718, 9.0306e-05, -7.6471e-06),
    11: (-1.6087, -0.0026063, 0.0020418, -0.00047481, 6.5525e-05, -2.0285e-06),
    12: (-11.32, -0.0068123, 0.00075354, -6.2623e-05, 3.4191e-06, -4.4273e-10),
    13: (-3.3949, -0.00086463, 1.8401e-05, 7.8144e-06, 3.8484e-07, -1.3099e-08),
    14: (-100.0, -0.0019093, 0.00010663, 6.0381e-06, -1.7304e-07, 3.2425e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.5008, 1.26, 1.78),  # 1
    (5.8592, 3.2384, None),
    (-187.07, 0.7, 1.51),
    (3.697, 3.1884, None),
    (-5.3519, 2.23, 1.54),  # 5
    (-6.3387, 0.1517, None),
    (11.0187, 2.8, 1.85),
    (-11.0187, 0.0984, None),
    (INF, 0.2845, None),
    (15.893, 2.25, 1.64),  # 10
    (1.2788, 3.951, 1.52),
    (-5.5071, 0.2729, None),
    (9.3095, 1.942, 1.53),
    (55.2895, 1.2064, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 1.353, None),
    (INF, 0.4, 1.52),
    (INF, 0.646239, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12443010B2/table-22")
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
