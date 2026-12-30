"""Miniature camera lens, 6 elements, 4.439 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27959, 0.0040231, 0.0067026, -0.030338, -2.1444e-05, 0.0063824, 0.018449, -0.025665),
    2: (132.11, -0.11638, 0.1201, -0.045469, -0.052764, 0.0081911, 0.018625, -0.01017),
    3: (54.28, -0.13949, 0.19491, -0.065021, -0.038726, -0.0013055, 0.015698, 0.00047173),
    4: (4.8595, -0.057717, 0.10055, -0.030172, 0.0059569, -0.028337, 0.052118, -0.026301),
    5: (0.0, -0.10762, -0.018981, -0.0094855, -0.021024, 0.050514, 0.0050887, -0.007104),
    6: (-5.6896, -0.087026, -0.033485, 0.010429, 0.018292, -0.011256, 0.004764, 0.0019431),
    7: (-104.15, -0.1097, 0.076186, -0.012382, -0.0015683, 0.0013886, -0.0014194, 0.00030746),
    8: (-141.9, -0.1118, 0.060513, -0.0022447, -0.002334, -0.00031233, 0.00012931, 3.024e-06),
    9: (-4.6012, -0.065164, 0.0044634, 0.00010445, -0.00097313, 0.00059229, -0.00018911, 2.2656e-05),
    10: (0.0, 0.023954, -0.029799, 0.0091089, -0.001555, 0.00017148, -1.5417e-05, 7.7199e-07),
    11: (-1.8335, 0.020645, -0.015844, 0.0058113, -0.00099054, 8.9633e-05, -4.2272e-06, 8.3204e-08),
    12: (-5.251, 0.0070971, -0.0080487, 0.0026524, -0.00051374, 5.2471e-05, -2.6792e-06, 5.8379e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.685, 0.564, 1.5439),  # 1
    (15.427, 0.062, None),
    (8.644, 0.311, 1.6448),
    (3.026, 0.438, None),
    (-24.145, 0.307, 1.713),  # 5
    (-6.652, 0.322, None),
    (-5.566, 0.433, 1.6355),
    (-15.675, 0.371, None),
    (2.831, 0.691, 1.5352),
    (-13.133, 0.635, None),  # 10
    (-1.363, 0.268, 1.713),
    (-6.314, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.14, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310217B1/table-1")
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
