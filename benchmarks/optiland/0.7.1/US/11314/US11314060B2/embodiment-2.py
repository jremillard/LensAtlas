"""Miniature camera lens, 6 elements, f/1.84. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.031877, -0.0007314, -0.0049685, 0.00098774, 0.027979, -0.069724, 0.068304, -0.022715, -0.0030904, 0.0023802),
    2: (42.741, -0.087465, 0.14201, -0.12843, 0.070731, -0.022637, 0.0080485, -0.002546, -0.00023042, -0.00024184),
    3: (1.906, -0.22498, 0.31605, -0.13175, -0.47093, 1.3169, -1.7963, 1.4119, -0.5987, 0.10537),
    4: (-7.685, -0.14886, 0.23591, -0.18177, -0.023979, 0.12655, -0.022845, -0.048155, -0.040644, 0.06289),
    5: (-442.94, -0.038186, -0.392, 1.8949, -6.3509, 13.004, -16.737, 13.265, -5.9816, 1.1876),
    6: (-4.1681, -0.24248, -0.042826, 0.47623, -1.4525, 2.182, -2.0255, 1.218, -0.42394, 0.056877),
    7: (0.0, -0.36181, 0.17592, 0.078506, -0.22522, 0.23228, -0.32146, 0.36423, -0.16174, 0.014562),
    8: (0.0, -0.26205, 0.084665, 0.15365, -0.2393, 0.16769, -0.069874, 0.017488, -0.0060595, 0.0041167),
    9: (0.0, -0.062058, -0.12164, 0.046509, 0.083262, -0.13097, 0.072671, -0.023739, 0.0051062, -0.00078602),
    10: (-2.5917, 0.049769, -0.11364, 0.066803, -0.016716, 0.0098183, -0.0060975, 0.0016547, -0.00022549, 1.4151e-05),
    11: (-2.9679, -0.17326, 0.076701, -0.009222, -0.00091651, 0.00020882, 3.2024e-05, -1.0776e-05, 1.0251e-06, -3.6305e-08),
    12: (-16.526, -0.1307, 0.065647, -0.025367, 0.0065266, -0.0010953, 0.00011132, -6.404e-06, 1.8185e-07, 5.0717e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.797, 0.614, 1.5439),  # 1
    (11.225, 0.129, None),
    (4.325, 0.22, 1.6713),
    (2.572, 0.332, None),
    (9.095, 0.334, 1.5439),  # 5
    (11.263, 0.114, None),
    (-21.816, 0.321, 1.6713),
    (-331.005, 0.317, None),
    (-26.683, 0.44, 1.5439),
    (-1.6, 0.552, None),  # 10
    (-4.226, 0.27, 1.5352),
    (2.282, 0.644, None),
    (INF, 0.11, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314060B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
