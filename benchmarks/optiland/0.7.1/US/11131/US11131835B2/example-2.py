"""Miniature camera lens, 5 elements, 3.93 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4726951, -0.002482468, 0.1568026, -0.4540849, 0.853695, -0.9527863, 0.5879519, -0.1595, 0.0, 0.0),
    3: (0.0, -0.1254394, 0.2417127, -0.4426186, 0.6266254, -0.5548048, 0.2463519, -0.0454397, 0.0, 0.0),
    4: (10.00008, -0.2444044, 0.8326968, -1.583368, 2.322305, -2.178206, 1.12968, -0.2330586, 0.0, 0.0),
    5: (-8.332713, -0.0979951, 0.2944891, 0.8110366, -3.953553, 7.887309, -7.762167, 3.210163, 0.0, 0.0),
    6: (0.0, -0.1540347, -0.6526134, 3.756337, -10.94578, 12.98693, 8.800188, -43.8772, 47.21995, -17.5),
    7: (0.0, -0.1487336, -0.03990952, 0.4335981, -2.027196, 5.000961, -7.044935, 5.698956, -2.432795, 0.4214481),
    8: (0.0, 0.008156777, -0.1224879, 0.144522, -0.1292895, 0.0575074, -0.005498373, -0.002478901, 0.0003777081, 2.95302e-05),
    9: (-3.698988, -0.003934181, -0.1247836, 0.1948506, -0.1821976, 0.1194737, -0.04988675, 0.01211943, -0.001534305, 7.674029e-05),
    10: (-0.8514554, -0.1394455, 0.02372341, 0.05992698, -0.04147759, 0.01182572, -0.001419348, -2.583688e-05, 2.262848e-05, -1.56329e-06),
    11: (-9.125963, -0.1163086, 0.06679563, -0.02960548, 0.009252368, -0.001999238, 0.0002832885, -2.50656e-05, 1.34096e-06, -3.733894e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.4756, None),  # 1
    (1.366, 0.647, 1.544),
    (4.923, 0.1222, None),
    (15.3559, 0.205, 1.671),
    (3.7822, 0.296, None),  # 5
    (9.7439, 0.31, 1.661),
    (15.1618, 0.5666, None),
    (-7.2545, 0.6402, 1.544),
    (-1.1599, 0.1821, None),
    (-4.8816, 0.471, 1.535),  # 10
    (1.4023, 0.3, None),
    (INF, 0.21, 1.517),
    (INF, 0.6056, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11131835B2/example-2")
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
