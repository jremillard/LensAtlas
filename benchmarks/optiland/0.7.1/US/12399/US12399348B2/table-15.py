"""Wide-angle lens, 5 elements, 2.02 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.098  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-10.8985, -0.25286, 3.117, -110.51, 2022.1, -23750.0, 179030.0, -837290.0, 2203900.0, -2478200.0),
    2: (90.0, -0.61017, -1.1571, -8.1833, 371.09, -5432.3, 42784.0, -189380.0, 441760.0, -417220.0),
    3: (-24.4495, -0.50149, -0.52419, 7.1213, 11.648, -685.04, 7280.2, -37405.0, 93082.0, -88528.0),
    4: (-6.7595, 0.27536, -11.674, 131.02, -820.8, 3374.1, -9096.7, 15224.0, -14395.0, 6004.7),
    5: (-10.3924, 0.34014, -7.8168, 60.865, -310.76, 1077.2, -2508.9, 3753.1, -3254.4, 1236.0),
    6: (-2.1154, 0.1576, -2.3519, 8.6479, -19.254, 26.27, -20.085, 6.5059, -0.02332, -0.053823),
    7: (-10.1716, -0.16758, 1.3433, -8.0516, 47.254, -187.96, 523.16, -1035.2, 1408.2, -1234.6),
    8: (-1.6027, 0.73165, -3.8818, 12.496, -30.344, 58.647, -92.91, 121.86, -121.77, 81.604),
    9: (-0.9053, -0.67912, 1.3025, -4.0068, 9.7517, -16.604, 19.854, -16.839, 10.15, -4.3096),
    10: (-4.2948, -0.057499, -0.30428, 0.80661, -1.2485, 1.3715, -1.1178, 0.6798, -0.30537, 0.099228),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.4343, 0.2809, 1.55),  # 1
    (-1553.3333, 0.1149, None),
    (-2.3967, 0.2589, 1.55),
    (-1.5166, 0.03, None),
    (1.793, 0.215, 1.68),  # 5
    (1.6055, 0.2728, None),
    (-1.287, 0.6689, 1.55),
    (-0.561, 0.03, None),
    (1.1733, 0.328, 1.62),
    (0.4913, 0.4517, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.348101, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12399348B2/table-15")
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
