"""Miniature camera lens, 8 elements, 3.152 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.076732, 0.0050124, 0.012612, 0.029449, -0.04163, 0.07261, -0.058502, 0.06508),
    2: (-133.23, -0.17673, 0.45108, -0.3709, 0.36202, -0.43758, -0.25334, 0.67087),
    3: (-32.307, -0.13823, 0.3679, -0.4813, 0.46492, -0.26979, -0.46523, 0.5714),
    4: (-11.634, 0.13411, -0.23517, 0.47884, -0.5844, 0.31738, -0.026658, -0.04024),
    5: (-12.228, -0.0034063, -0.0037275, 0.011664, -0.037523, 0.055405, 0.076007, -0.063203),
    6: (112.96, -0.0048457, -0.033308, 0.0014273, -0.0015155, -0.010607, -0.0067469, 0.060096),
    7: (434.23, -0.032026, 0.010666, -0.0096027, -0.0063972, 0.0033356, 0.0081947, -0.005817),
    8: (55.271, -0.020813, -0.036372, -0.0014288, -0.004185, -0.0011159, -0.0028532, 6.7118e-05),
    9: (1144.7, -0.059513, -0.031455, -0.023466, 0.0044388, 0.0010877, 0.00047242, -0.00084964),
    10: (67.901, -0.17538, 0.11455, -0.10701, -0.11694, 0.30803, -0.20752, 0.045363),
    11: (1.186, -0.045472, 0.23191, -0.42921, 0.39873, -0.17441, 0.022992, -0.0010882),
    12: (-17.143, -0.14871, 0.26588, -0.3028, 0.21805, -0.080312, 0.011906, 0.00017897),
    13: (-17.044, -0.042712, 0.052091, -0.08717, 0.052159, -0.017321, 0.0026097, -5.4587e-05),
    14: (-86.067, 0.003034, 0.010022, -0.026892, 0.011151, -0.0017264, 8.0044e-05, -3.9441e-06),
    15: (339.94, -0.34403, 0.18795, -0.058711, 0.013497, -0.002278, 0.00023159, -1.0021e-05),
    16: (-3.4462, -0.23369, 0.16113, -0.075278, 0.022776, -0.0041773, 0.00041478, -1.7017e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.717, 0.384, 1.5439),  # 1
    (3.254, 0.024, None),
    (1.95, 0.348, 1.64),
    (1.784, 0.208, None),
    (6.431, 0.289, 1.5439),  # 5
    (-11.419, 0.051, None),
    (-21.369, 0.158, 1.5661),
    (-15.395, 0.068, None),
    (-36.456, 0.175, 1.5439),
    (-9.922, 0.11, None),  # 10
    (-2.116, 0.156, 1.64),
    (-3.025, 0.24, None),
    (2.908, 0.764, 1.5439),
    (-5.578, 0.345, None),
    (46.705, 0.264, 1.5346),  # 15
    (1.326, 0.212, None),
    (INF, 0.21, 1.517),
    (INF, 0.206, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11480769B2/table-1")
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
