"""Miniature camera lens, 6 elements, 3.607 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0172, -0.1161, 0.061953, -0.059419, -0.010451, 0.011228, 0.076916, -0.061399),
    2: (-2.9793, -0.1377, 0.20627, -0.11117, -0.34104, 0.22231, 0.64937, -0.5737),
    3: (0.38781, -0.24183, 0.21099, -0.24394, -0.13966, 0.15473, 0.1801, -0.20454),
    4: (-0.035, -0.12486, 0.0018057, 0.036603, 0.0047431, -0.083026, -0.081279, 0.1573),
    5: (-3.7654, -0.18772, 0.020436, -0.052064, 0.063074, 0.04115, -0.10773, 0.099649),
    6: (-0.17793, -0.03943, -0.10635, 0.03683, 0.10002, -0.047337, -0.12302, 0.10129),
    7: (0.0, -0.14283, 0.02272, -0.027759, -0.012495, 0.044146, 0.055227, -0.06914),
    8: (2.3969, -0.1041, 0.034238, 0.02267, 0.0079013, 0.016614, 0.0083736, 0.00056824),
    9: (-4.2242, -0.064302, -0.011553, -0.012181, 0.0076438, 0.0019104, -0.0031099, -0.00088985),
    10: (-4.3095, 0.0062402, -0.0257, 0.001306, 0.0020496, 0.00072333, 0.00039067, -0.0002143),
    11: (-0.13702, -0.10639, 0.017746, 0.00036117, -5.524e-05, -7.4549e-06, -9.8526e-06, 1.2944e-06),
    12: (-6.2383, -0.045076, 0.0091297, -0.0014997, 9.1627e-05, -7.3201e-07, -1.5255e-07, -7.1336e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.837, 0.215, 1.6713),  # 1
    (1.266, 0.039, None),
    (1.391, 0.558, 1.5445),
    (7.4, 0.134, None),
    (1.966, 0.23, 1.618),  # 5
    (2.509, 0.399, None),
    (-4.131, 0.34, 1.702),
    (-2.34, 0.443, None),
    (-0.773, 0.23, 1.6713),
    (-1.053, 0.035, None),  # 10
    (1.673, 0.963, 1.5352),
    (1.407, 0.803, None),
    (INF, 0.21, 1.5168),
    (INF, 0.1, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11163138B2/embodiment-1")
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
