"""Miniature camera lens, 6 elements, 6.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0535, -0.00714, -0.00563, 0.000855, -0.00209, -0.00034),
    3: (5.0, 0.044009, -0.02439, 0.004652, 0.007854, -0.00398),
    4: (5.0, 0.048091, 0.002453, -0.03806, 0.055701, -0.02582),
    5: (5.0, 0.033611, 0.069284, -0.16039, 0.25321, -0.15056),
    6: (-2.5496, 0.093483, 0.026805, 0.014567, 0.05012, 0.007668),
    7: (-0.7669, 0.043082, 0.026508, -0.09869, 0.16095, -5.1e-11),
    8: (5.0, -0.18306, -0.14385, -0.13446, -0.0532, 1.48e-09),
    9: (5.0, -0.13237, -0.08028, 0.020739, -0.03492, 0.043565),
    10: (3.2799, 0.059025, 0.01884, -0.00725, 0.000723, -2.1e-05),
    11: (-99.0, 0.049976, 0.045438, -0.0855, 0.040896, -0.00718),
    12: (-19.2625, -0.08021, 0.0375, -0.00594, 0.000268, 1.78e-05),
    13: (-12.584, -0.04626, -0.00485, 0.006506, -0.00201, 0.000214),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5469, None),  # 1
    (1.5496, 0.942, 1.55),
    (-9.7247, 0.03, None),
    (125.3441, 0.23, 1.67),
    (3.5274, 0.3643, None),  # 5
    (7.7106, 0.2484, 1.55),
    (3.5599, 0.4259, None),
    (-8.6927, 0.3355, 1.65),
    (-3.7218, 0.1257, None),
    (-2.254, 0.23, 1.55),  # 10
    (-7.4377, 0.9493, None),
    (-3.1966, 0.7621, 1.55),
    (-7.1889, 0.257, None),
    (INF, 0.11, 1.52),
    (INF, 0.4, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11709349B2/example-1")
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
