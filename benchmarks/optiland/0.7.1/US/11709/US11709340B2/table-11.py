"""Miniature camera lens, 7 elements, 4.16 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 2.29087

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.019401, -0.0062348, 0.0049209, -0.0028311, 0.0011089, -0.00028882, 4.749e-05, -4.452e-06, 1.7956e-07),
    2: (0.0, 0.026383, -0.0085991, 0.021156, -0.026567, 0.020367, -0.0096431, 0.0027524, -0.00043247, 2.8474e-05),
    3: (0.0, -0.015831, 0.01103, -0.0054585, -0.0014039, 0.0042251, -0.0029636, 0.0010527, -0.00019328, 1.4545e-05),
    4: (0.0, -0.048314, 0.017593, -0.042764, 0.091566, -0.11618, 0.083264, -0.03122, 0.0048107, 0.0),
    6: (0.0, -0.01447, 0.0061054, -0.028239, 0.046093, -0.049887, 0.034289, -0.014185, 0.003202, -0.00029341),
    7: (0.0, -0.0068881, -0.032069, 0.068834, -0.10519, 0.099745, -0.059431, 0.021764, -0.0044868, 0.00040009),
    8: (0.0, -0.093653, 0.068307, -0.12736, 0.26266, -0.34595, 0.29086, -0.14836, 0.041143, -0.0047261),
    9: (0.0, 0.043333, -0.31061, 0.45283, -0.413, 0.27125, -0.12453, 0.037395, -0.0066415, 0.00053733),
    10: (0.0, 0.18746, -0.34427, 0.37563, -0.29293, 0.16415, -0.06478, 0.017007, -0.0026525, 0.00018477),
    11: (0.0, 0.026238, 0.0023418, 0.0038237, -0.023501, 0.021949, -0.010017, 0.0025311, -0.00033708, 1.8415e-05),
    12: (-1.0, -0.016232, -0.039623, 0.016968, 0.00076172, -0.0045067, 0.002099, -0.00045254, 4.843e-05, -2.078e-06),
    13: (-1.0, 0.020658, -0.080981, 0.054778, -0.023208, 0.006192, -0.001008, 9.6095e-05, -4.8837e-06, 1.0095e-07),
    14: (-1.0, -0.095934, 0.019466, -0.0037099, 0.00092233, -0.00016789, 1.8301e-05, -1.1606e-06, 3.9901e-08, -5.7802e-10),
    15: (-1.0, -0.084874, 0.024278, -0.0057622, 0.00099435, -0.00011428, 8.3785e-06, -3.7454e-07, 9.2829e-09, -9.7666e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-12.732, 0.8, 1.68),  # 1
    (-12.7425, 0.03, None),
    (2.2913, 0.9259, 1.55),
    (2.942, 0.285, None),
    (INF, 0.1203, None),  # 5
    (2.9205, 0.6376, 1.55),
    (-30.2747, 0.788, None),
    (-2.5653, 0.4701, 1.68),
    (-5.3166, 0.03, None),
    (-34.697, 0.6932, 1.55),  # 10
    (24.9124, 0.03, None),
    (2.0187, 0.5739, 1.67),
    (2.5385, 0.1801, None),
    (2.4557, 0.7363, 1.54),
    (2.2619, 0.4715, None),  # 15
    (INF, 0.11, 1.52),
    (INF, 0.1619, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11709340B2/table-11")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=30.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
