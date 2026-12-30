"""Miniature camera lens, 6 elements, 4.298 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.54758, 0.0010688, -0.0067911, -0.022719, -0.0030922, -0.0088322, 0.0070878, -0.0091276),
    2: (13.221, -0.12802, 0.086096, -0.038063, -0.033803, 0.0091383, 0.0044829, -0.0038983),
    3: (30.251, -0.14948, 0.19441, -0.058376, -0.02636, 0.0084456, 0.01231, -0.0075224),
    4: (5.6783, -0.032006, 0.074453, -0.0246, 0.018834, -0.034823, 0.041816, -0.018035),
    5: (0.0, -0.064834, -0.014389, -0.014671, -0.011134, 0.035598, -0.017506, 0.018497),
    6: (-29.538, -0.07854, -0.017887, 0.011642, 0.0064964, -0.013429, 0.0092039, -0.0010794),
    7: (-33.653, -0.1239, 0.071452, -0.01384, -0.00028103, 0.002525, -0.0012736, 0.00011073),
    8: (-24.442, -0.12003, 0.059973, -0.0012786, -0.0021424, -0.00032468, 0.00011314, -1.6961e-06),
    9: (-2.0973, -0.062094, 0.0011198, 0.00045414, -0.00094257, 0.00059386, -0.00019157, 1.9062e-05),
    10: (0.0, 0.021893, -0.028054, 0.0089453, -0.0015935, 0.00016831, -1.6467e-05, 1.1651e-06),
    11: (-1.7591, 0.022223, -0.0157, 0.0058167, -0.00099041, 8.9635e-05, -4.2322e-06, 8.422e-08),
    12: (-13.029, 0.0048779, -0.0082647, 0.0026549, -0.00051157, 5.2727e-05, -2.6555e-06, 5.9625e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.967, 0.446, 1.713),  # 1
    (7.002, 0.049, None),
    (6.767, 0.253, 1.6448),
    (3.21, 0.382, None),
    (-20.812, 0.739, 1.5439),  # 5
    (-4.35, 0.329, None),
    (-3.553, 0.3, 1.6355),
    (-11.988, 0.318, None),
    (3.73, 0.524, 1.741),
    (-24.794, 0.842, None),  # 10
    (-1.508, 0.253, 1.5352),
    (-9.747, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.174, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10429610B2/table-5")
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
