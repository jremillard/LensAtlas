"""Miniature camera lens, 5 elements, 5.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-9.3276, 0.41524, -0.74419, 1.7702, -3.5984, 5.5755, -6.0101, 4.1924, -1.6897, 0.29883),
    2: (-9.2723, -0.012009, 0.078011, -0.37994, 1.4119, -3.3864, 5.1703, -4.8537, 2.5573, -0.57914),
    3: (-3.5309, 0.011402, 0.080007, 0.23759, -1.5432, 4.019, -6.0205, 5.2959, -2.5166, 0.4871),
    4: (-68.8602, 0.042995, 0.24061, -0.65634, 2.3092, -5.6113, 8.9388, -8.4466, 4.2247, -0.78311),
    5: (99.0, -0.15521, 0.12099, -0.24229, 1.2642, -3.4602, 6.0226, -6.3983, 3.7362, -0.92208),
    6: (-99.0, -0.11632, 0.19477, -0.56898, 1.8268, -3.5506, 4.4791, -3.5315, 1.5692, -0.30249),
    7: (-4.885, -0.14945, 0.031875, -0.049977, 0.068214, -0.052352, 0.02628, -0.0083396, 0.0014965, -0.00011546),
    8: (-4.0933, -0.083742, 0.01728, -0.014135, 0.017387, -0.012299, 0.0049697, -0.0011495, 0.00014217, -7.3182e-06),
    9: (0.7072, -0.060152, 0.038631, -0.017097, 0.0048801, -0.0010592, 0.00019681, -2.7825e-05, 2.3684e-06, -8.6669e-08),
    10: (-69.6997, -0.043112, 0.0073788, -0.00032209, 0.00054347, -0.00036486, 9.1289e-05, -1.1142e-05, 6.7297e-07, -1.6184e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4176, 0.6516, 1.55),  # 1
    (14.5256, 0.24, None),
    (-4.7525, 0.23, 1.64),
    (6.5742, 0.3914, None),
    (98.8112, 0.2453, 1.67),  # 5
    (-17.7488, 1.1026, None),
    (3.094, 0.3295, 1.55),
    (1.7967, 0.4008, None),
    (6.7764, 0.6713, 1.64),
    (5.7983, 0.1574, None),  # 10
    (INF, 0.3, 1.52),
    (INF, 0.59, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11372208B2/table-7")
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
