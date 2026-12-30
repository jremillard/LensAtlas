"""Miniature camera lens, 7 elements, 7.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.0667, 0.0014277, -0.00028, -0.00025, 0.00011612, -7.3217e-05, -0.0003),
    3: (-30.0, -0.0016669, -0.00033, -9.3e-05, -3.6174e-05, -3.68e-05, -5.4e-05),
    4: (-0.2849, -0.00015874, 0.001586, 0.002811, 0.0029427, 0.0013642, -0.00115),
    5: (2.984, 0.011742, 0.006268, 0.007123, 0.0083191, 0.0047823, 0.004962),
    6: (3.6514, 0.038656, -0.0041, 0.001789, 0.00065749, 0.0010313, 0.003222),
    7: (-2.2682, 0.0037601, 0.001846, 0.001469, 0.0012978, 0.00064312, -0.00022),
    8: (2.0257, -0.019202, 0.021832, 0.003485, 0.0016864, 0.00039375, -0.00028),
    9: (-0.1944, 0.00013275, 0.001988, 0.000772, 5.5041e-05, -1.5111e-06, 0.000421),
    10: (-30.0, -0.012454, -0.01427, -0.0015, 6.189e-06, -6.5446e-05, -0.00029),
    11: (0.7608, -0.00064962, 2.37e-05, -0.00017, -0.00020167, -3.0273e-05, 7.92e-06),
    12: (-23.4222, -0.0012886, 0.002125, 0.000168, 1.9049e-05, -1.5616e-05, -1.9e-06),
    13: (1.3454, 0.023036, -0.00071, 0.00079, -0.00012166, -4.3878e-06, -6.2e-08),
    14: (-4.8717, -0.01235, 0.002232, 0.00017, -3.5536e-05, 3.9347e-07, 1.75e-08),
    15: (-29.9881, -0.013219, 0.000603, -0.00026, 9.789e-06, 6.0415e-07, 4.27e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5492, None),  # 1
    (1.6792, 0.8137, 1.55),
    (100.4915, 0.1504, None),
    (6.7106, 0.2383, 1.67),
    (2.3386, 0.5764, None),  # 5
    (-5.577, 0.2897, 1.64),
    (-3.9071, 0.02, None),
    (-4.3075, 0.2, 1.55),
    (-5.1792, 0.02, None),
    (9.0717, 0.2, 1.55),  # 10
    (3.7125, 1.1023, None),
    (-6.2283, 0.2916, 1.64),
    (-4.06, 1.0092, None),
    (-1.6859, 0.429, 1.54),
    (-4.8186, 0.6095, None),  # 15
    (INF, 0.11, 1.52),
    (INF, 0.2, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11747594B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
