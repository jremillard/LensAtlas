"""Wide projection zoom with an intermediate image, 7.22 to 7.73 mm, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 43
EPD = 0.36  # no value depends on it
DISTANCE = 1100.0  # of the object

POSITIONS = {  # d30, d32, d34, d40, d45, d61
    1: (5.1448, 11.8357, 76.1761, 2.1869, 17.0344, 0.01256),
    2: (4.4529, 12.1416, 73.502, 6.5524, 15.7291, 0.01845),
    3: (3.5909, 12.5089, 70.5797, 11.2141, 14.4844, 0.02641),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 3.56263e-05, -6.70122e-07, -3.52652e-08, 1.52095e-09, -1.70058e-11, -4.88886e-14, 2.31926e-15, -1.29625e-17),
    2: (-0.81316, 7.2609e-05, -4.669e-06, 9.0785e-09, 1.40082e-10, 6.57697e-13, 4.33351e-15, 3.0792e-16, -7.76577e-18),
    11: (0.0, 0.0, -1.74363e-05, 0.0, -3.14611e-08, 0.0, -1.57381e-10, 0.0, -9.46957e-13),
    12: (0.0, 0.0, 3.32932e-06, 0.0, 4.08635e-09, 0.0, 5.86116e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d32, d34, d40, d45, d61):
    """Surfaces 1 to 61: radius, thickness, index."""
    return [
        (107.9394, 9.719, 1.5094),  # 1
        (34.6508, 22.1708, None),
        (70.5448, 3.5, 1.72916),
        (36.3043, 9.8339, None),
        (64.4075, 2.55, 1.8348),  # 5
        (26.0101, 18.6506, None),
        (-103.0375, 15.0, 1.8042),
        (600.6313, 1.7536, None),
        (191.4787, 8.0831, 1.8042),
        (-92.4413, 10.2544, None),  # 10
        (-26.4132, 9.6315, 1.51623),
        (-20.2563, 0.5, None),
        (-332.0591, 8.3229, 1.497),
        (-26.1758, 1.5341, None),
        (-30.6537, 2.5, 1.86966),  # 15
        (156.2827, 0.5964, None),
        (166.1256, 12.5, 1.497),
        (-37.7817, 0.5159, None),
        (-289.2729, 5.0984, 1.497),
        (-77.1999, 52.0218, None),  # 20
        (176.8657, 11.7519, 1.92286),
        (-176.7349, 0.2, None),
        (45.8664, 6.9652, 1.92286),
        (54.5927, 0.2, None),
        (39.8574, 8.1297, 1.92286),  # 25
        (49.7964, 8.8305, None),
        (196.8662, 2.65, 1.8042),
        (49.8357, 30.1351, None),
        (-41.1578, 11.0, 1.92286),
        (-44.0001, d30, None),  # 30
        (-70.2489, 11.0, 1.738),
        (101.9777, d32, None),
        (-164.3096, 9.6354, 1.86966),
        (-51.2066, d34, None),
        (470.5658, 15.0, 1.59282),  # 35
        (-66.1652, 6.0546, None),
        (-66.7582, 2.0, 1.5927),
        (-284.2042, 0.8827, None),
        (163.1938, 4.9444, 1.497),
        (-163.1938, d40, None),  # 40
        (42.5733, 5.1385, 1.5927),
        (96.6133, 4.3052, None),
        (INF, 7.9689, None),
        (73.7686, 1.5, 1.51633),
        (30.5383, d45, None),  # 45
        (-50.6439, 1.6195, 1.738),
        (66.5456, 3.0029, None),
        (198.1254, 5.7767, 1.437),
        (-52.2179, 1.0, None),
        (61.1962, 8.6275, 1.497),  # 50
        (-107.844, 7.9793, None),
        (53.0158, 2.5, 1.673),
        (37.6794, 3.3317, None),
        (44.266, 18.6007, 1.437),
        (-64.7684, 7.7806, None),  # 55
        (INF, 39.329, 1.5168),
        (INF, 4.5952, None),
        (INF, 0.55, 1.5168),
        (INF, 4.0, None),
        (INF, 1.9, 1.5168),  # 60
        (INF, d61, None),  # 61
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12481137B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
