"""Miniature camera lens, 5 elements, 3.403 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.49568, -0.044253, 0.018764, 0.075777, -6.418, 51.227, -194.34, 390.78, -401.42, 165.06),
    2: (-28.271, -0.23682, 1.2926, -10.892, 75.413, -343.0, 932.37, -1477.9, 1269.3, -458.62),
    3: (-180.01, -0.17282, 0.94843, -0.86534, -7.6741, 45.318, -155.84, 328.92, -366.61, 163.52),
    4: (8.8929, -0.086372, 0.38808, 2.2298, -18.204, 68.637, -167.46, 260.59, -228.55, 84.691),
    5: (-44.065, -0.14633, -0.60441, 5.186, -25.586, 78.725, -152.48, 177.89, -113.61, 30.454),
    6: (5.894, -0.23089, 0.10225, -0.88688, 4.2671, -11.524, 18.444, -17.602, 9.2414, -2.0255),
    7: (9.3299, -0.034219, 0.17427, -1.0534, 2.7058, -3.9534, 3.4876, -1.8456, 0.53321, -0.062642),
    8: (-1.1759, -0.023652, 0.12976, -0.31501, 0.41874, -0.28611, 0.1185, -0.036458, 0.0082135, -0.00089828),
    9: (-18.545, -0.31935, 0.18869, -0.046907, -0.0052067, 0.0072134, -0.0021828, 0.00033006, -2.5578e-05, 8.0808e-07),
    10: (-6.0179, -0.16911, 0.10429, -0.040954, 0.0091414, -0.00070927, -0.00017892, 5.4544e-05, -5.6776e-06, 2.1645e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.532, 0.498, 1.5444),  # 1
    (5.626, 0.058, None),
    (201.854, 0.213, 1.661),
    (6.313, 0.229, None),
    (3.313, 0.305, 1.5444),  # 5
    (3.449, 0.405, None),
    (-5.062, 0.438, 1.5444),
    (-1.459, 0.613, None),
    (1.038, 0.227, 1.5346),
    (0.62, 0.513, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.424, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11892600B2/embodiment-3")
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
