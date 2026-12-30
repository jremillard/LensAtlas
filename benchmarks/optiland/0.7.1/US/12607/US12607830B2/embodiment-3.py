"""Camera lens, 7 elements, 2.733 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    3: (4343.4, 0.14759, 0.15198, -0.080154, 0.34102, -0.14337, 0.11114, 0.38021, 0.15477, -0.18153, -0.087273),
    4: (-101.07, 0.14243, 0.016939, 0.016478, 0.15301, -0.1679, 0.28309, 0.05196, -0.28203, 0.30262, 0.12279),
    5: (7.0284, 0.039491, -0.042163, 0.020781, -0.011797, 0.0011687, 0.01606, -0.00056514, -0.0071584, 0.0095724, -0.0021118),
    6: (44951.0, 0.0048567, -0.040893, -0.0044648, 0.035624, -0.021445, -0.00071358, 0.034961, 0.0077565, -0.0026218, -0.0031523),
    7: (-2.5166, -0.09041, -0.04744, 0.059028, -0.02897, -0.0080027, 0.029357, 0.0063197, -0.016645, 0.0098943, 0.0006132),
    8: (-5.2616, -0.066822, -0.017534, 0.063788, 0.066076, -0.18845, 0.13548, 0.068822, -0.18656, 0.11649, -0.020511),
    11: (-45.626, -0.85651, 1.8734, -4.5129, 4.3967, 1.6666, -7.4607, -1.7394, 16.663, -15.854, 4.5065),
    12: (-23.993, -1.3108, 2.3488, -3.9657, 1.2434, 6.0194, -13.012, 8.6436, 2.5924, -5.9502, 3.881),
    13: (-22.974, -3.3585, -4.6665, 36.821, -79.758, 37.956, 39.26, -13.882, -87.856, 176.93, -124.25),
    14: (-0.7413, -6.5421, 8.6469, -2.4356, -9.2375, 5.4834, 6.3437, -9.8039, 10.453, -7.3481, 1.4794),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.694, 0.796, 1.7),  # 1
    (1.225, 1.006, None),
    (-74.076, 0.244, 1.661),
    (-7.716, 0.281, None),
    (3.084, 0.344, 1.537),  # 5
    (177.131, 0.186, None),
    (5.046, 0.149, 1.661),
    (2.479, 0.03, None),
    (3.588, 0.547, 1.5891),
    (-2.145, 1.09, None),  # 10
    (4.202, 0.277, 1.661),
    (2.114, 0.387, None),
    (2.74, 0.973, 1.537),
    (2.494, 0.28, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.203, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12607830B2/embodiment-3")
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
