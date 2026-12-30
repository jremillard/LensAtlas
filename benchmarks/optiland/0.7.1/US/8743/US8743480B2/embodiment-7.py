"""Wide-angle lens, 5 elements, 2.13 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-16.329, 0.025177, -0.0029, -5.9233e-05, 0.0002063, -3.9178e-05, 2.7636e-06, 0.0),
    2: (-19.966, 0.044876, -0.018, 0.011067, -0.0047106, 0.0013516, -0.00016795, 0.0),
    3: (3.0, -0.073885, -0.1854, 1.4276, -4.3439, 8.5483, -7.7488, 0.0),
    4: (4.9978, -0.3594, 0.12342, 2.1539, -4.2357, 0.22421, -3.1319e-08, 0.0),
    6: (-2.281, -0.407, 0.64067, -2.1794, 2.9501, 3.9027, -7.9339, 0.0),
    7: (-5.7057, -0.59707, 0.75347, -0.93019, 0.69246, -0.36312, 0.12553, 0.0),
    8: (-3.0635, -0.6105, 1.7459, -2.193, 1.4619, -0.45017, 0.028297, 0.0),
    9: (-0.68194, -0.14256, 0.66792, -0.61363, 0.31062, -0.088358, 0.010791, 0.0),
    10: (-5.9412, -0.0085025, -0.045501, 0.030216, -0.01202, 0.0028239, -0.00032853, 1.4129e-05),
    11: (-0.49205, -0.074592, -0.025093, 0.023219, -0.0091454, 0.0019288, -0.00021655, 9.9178e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.761, 0.642, 1.535),  # 1
    (-2.735, 0.525, None),
    (-2.569, 0.252, 1.535),
    (-3.855, -0.029, None),
    (INF, 0.175, None),  # 5
    (3.654, 1.129, 1.542),
    (-1.012, 0.497, None),
    (-0.471, 0.362, 1.64),
    (-1.343, 0.095, None),
    (0.768, 0.736, 1.544),  # 10
    (1.739, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.313, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8743480B2/embodiment-7")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
