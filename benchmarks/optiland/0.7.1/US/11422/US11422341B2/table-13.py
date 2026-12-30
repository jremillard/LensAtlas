"""Wide-angle lens, 6 elements, 2.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.537873

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-29.9609, 0.40484, -0.50661, 0.501, -0.33507, 0.14061, -0.033085, 0.0032328, 0.0, 0.0),
    2: (0.4873, 1.1397, -2.2065, 4.5496, -7.2331, 8.2146, -5.7434, 1.6851, 0.0, 0.0),
    3: (0.4662, 0.043133, -0.41081, 0.27253, 1.1655, -4.4815, 5.6085, -2.4067, 0.0, 0.0),
    4: (1.4014, 0.028885, -0.40437, 3.6569, -17.52, 51.194, -83.621, 64.804, 0.0, 0.0),
    6: (2.6412, -0.014734, 0.45241, -8.4014, 72.926, -373.71, 1149.1, -2089.8, 2072.8, -863.23),
    7: (2.5505, -0.55314, 2.1859, -7.397, 21.816, -64.319, 156.83, -249.05, 218.34, -79.254),
    8: (-95.0, -0.96352, 2.4262, -3.9829, -5.8683, 50.931, -134.86, 195.15, -150.8, 48.225),
    9: (-9.9917, -0.40979, 0.32319, 2.9861, -15.201, 37.055, -53.481, 46.42, -22.329, 4.5647),
    10: (5.0, 0.043569, -0.42102, 2.6126, -7.7172, 13.927, -15.937, 11.255, -4.4731, 0.76423),
    11: (-0.2611, 0.13227, -0.098956, 0.31512, -0.3398, -0.10116, 0.83152, -0.91573, 0.41375, -0.068736),
    12: (5.0, -0.27944, -0.07059, 0.62753, -1.5486, 2.0953, -1.719, 0.83247, -0.21391, 0.022252),
    13: (-5.4119, -0.16569, 0.1494, -0.11397, 0.063169, -0.024161, 0.0061351, -0.00098242, 8.9372e-05, -3.5026e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.7788, 0.2883, 1.54),  # 1
    (13.5492, 0.2164, None),
    (1.3405, 0.3777, 1.67),
    (1.6451, 0.3448, None),
    (INF, 0.0522, None),  # 5
    (2.3612, 0.6147, 1.55),
    (-1.8113, 0.0731, None),
    (15.7285, 0.25, 1.67),
    (2.8477, 0.0725, None),
    (113.5385, 0.7268, 1.55),  # 10
    (-1.1424, 0.2599, None),
    (-1000.0, 0.7021, 1.54),
    (1.3098, 0.4654, None),
    (INF, 0.21, 1.52),
    (INF, 0.456, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11422341B2/table-13")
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
lens = build(ROWS, angle=58.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
