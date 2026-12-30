"""Wide-angle lens, 8 elements, 4.38 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.5111, 0.0363, -0.0099, 0.0039, -0.001, 0.0002, 0.0, 0.0),
    2: (-6.1427, 0.0365, -0.0132, 0.0088, -0.0035, 0.0009, -0.0001, 0.0),
    3: (-13.8745, 0.1187, -0.1125, 0.1082, -0.0772, 0.0365, -0.01, 0.0011),
    4: (-7.6187, -0.0257, 0.0157, -0.0118, 0.0037, 0.0003, -0.0011, 0.0003),
    6: (3.3628, -0.0172, -0.0079, 0.0045, -0.0134, 0.0122, -0.0067, 0.0011),
    7: (-1.8636, -0.0482, -0.0336, 0.0588, -0.0603, 0.033, -0.0097, 0.0011),
    8: (-0.3653, -0.0598, -0.0601, 0.087, -0.0762, 0.0405, -0.011, 0.0012),
    9: (-8.2092, -0.0214, 0.0073, -0.0391, 0.0304, -0.0091, 0.001, 0.0),
    10: (2.5029, -0.0431, 0.0754, -0.1436, 0.1203, -0.0517, 0.0113, -0.001),
    11: (-9.5128, -0.0223, 0.0216, -0.0467, 0.0395, -0.0167, 0.0034, -0.0003),
    12: (-22.7856, -0.0077, 0.0475, -0.0498, 0.0266, -0.0084, 0.0016, -0.0002),
    13: (-27.6029, -0.1574, 0.1096, -0.0496, 0.0152, -0.0029, 0.0003, 0.0),
    14: (-6.9216, 0.0305, -0.0041, -0.01, 0.0049, -0.0011, 0.0001, 0.0),
    15: (-23.647, 0.1982, -0.1121, 0.0346, -0.0071, 0.001, -0.0001, 0.0),
    16: (-3.8168, -0.1119, 0.0258, -0.004, 0.0006, -0.0001, 0.0, 0.0),
    17: (-3.0788, -0.0733, 0.0226, -0.0052, 0.0008, -0.0001, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.5729, 0.4333, 1.54),  # 1
    (-3.9206, 0.03, None),
    (2.3689, 0.6012, 1.54),
    (5.194, 0.161, None),
    (INF, 0.3758, None),  # 5
    (61.8096, 0.66, 1.54),
    (-3.9979, 0.1775, None),
    (-3.7517, 0.2558, 1.66),
    (-10.1765, 0.03, None),
    (-12.1314, 0.25, 1.54),  # 10
    (-11.8443, 0.4426, None),
    (-3.5108, 0.5, 1.57),
    (-17.134, 0.03, None),
    (2.097, 0.606, 1.54),
    (-14.5673, 0.5685, None),  # 15
    (2.1085, 0.502, 1.54),
    (1.1249, 0.705, None),
    (INF, 0.21, 1.517),
    (INF, 0.4113, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12085782B2/example-1")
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
