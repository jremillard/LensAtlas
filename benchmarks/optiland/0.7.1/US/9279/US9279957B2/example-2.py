"""Miniature camera lens, 5 elements, 4.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.8039625, 0.32419356, -0.15263307, 0.17557493, -0.040496896, -0.019482308, 0.033120131),
    3: (-2.8439549, 0.067036389, 0.063669727, -0.17213129, 0.19725783, -0.354805, 0.32643492),
    4: (-10.8171198, 0.15166971, 0.0089169351, 0.13902602, -0.71105789, 0.80972407, -0.023243392),
    5: (6.1695083, 0.11110231, 0.21270293, 0.005790757, -0.34191808, 0.31246773, 2.209492),
    6: (-5.7791782, -0.10704893, -0.043433343, 0.21641744, -0.26261512, -0.56542589, 0.0),
    7: (-10.2275791, -0.041792103, -0.036285513, 0.13643041, -0.054657167, 0.0010719305, 0.0),
    8: (-0.59653102, 0.022771633, 0.045548573, -0.15725047, 0.20386033, -0.099158165, 0.025065669),
    9: (-3.0251511, 0.047820241, 0.053515218, -0.077167322, 0.039134775, -0.0092206177, 0.00070112394),
    10: (-10.9984367, -0.070612037, 0.035601421, -0.010770954, 0.0021452429, -0.00024378785, 1.1627667e-05),
    11: (-10.9999986, -0.084541891, 0.034821211, -0.010955812, 0.0021033674, -0.00021903636, 9.4020312e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.329, None),  # 1
    (1.13267, 0.598, 1.5434),
    (261.35856, 0.058, None),
    (-24.28652, 0.2, 1.63551),
    (3.08695, 0.249, None),  # 5
    (-4.71522, 0.71, 1.63551),
    (-5.40306, 0.277, None),
    (-1.4692, 0.342, 1.5434),
    (-1.36496, 0.558, None),
    (31.17972, 0.312, 1.5434),  # 10
    (2.22683, 0.5, None),
    (INF, 0.3, 1.5168),
    (INF, 0.299, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9279957B2/example-2")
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
