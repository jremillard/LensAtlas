"""Camera lens, 5 elements, 16.478 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.9317e-05, 3.1747e-06, -4.296e-07, 0.0, 0.0, 0.0),
    2: (0.0, 0.00092222, -0.00011761, 3.1744e-06, 0.0, 0.0, 0.0),
    3: (-10.859, 0.0023729, -0.0038598, 0.0010791, -0.00012446, 4.7457e-06, 0.0),
    4: (0.0, 0.046614, -0.024695, 0.0071474, -0.0013064, 0.00015999, -1.0112e-05),
    5: (0.0, 0.013555, -0.0050604, -0.0012912, 0.00062364, -3.4468e-05, -3.232e-06),
    6: (0.0, -0.0027598, 0.0082922, -0.0086939, 0.0031651, -0.0005063, 3.2676e-05),
    7: (0.0, -0.00098487, 0.013209, -0.012364, 0.0052167, -0.0010819, 8.7987e-05),
    8: (-1.9155, 0.016941, -0.01117, 0.0050192, -0.0010912, 7.1087e-05, 3.5048e-06),
    9: (5.3947, 0.0058242, -0.018439, 0.011069, -0.0036454, 0.00061469, -4.2859e-05),
    10: (5.8437, -0.0088864, -0.0018093, 0.0014711, -0.00064484, 0.0001341, -1.2036e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.9634, 4.6, 1.5439),  # 1
    (-35.2721, 1.487, None),
    (-3.0679, 0.557, 1.6606),
    (-27.89, 0.53, None),
    (9.1298, 0.755, 1.6608),  # 5
    (-44.2634, 0.549, None),
    (-4.3992, 0.399, 1.615),
    (-4.2435, 0.05, None),
    (5.6357, 1.929, 1.5439),
    (5.8279, 0.5, None),  # 10
    (INF, 6.0, 1.7725),
    (INF, 1.964, None),
    (INF, 0.21, 1.5168),
    (INF, 1.05, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11287607B2/embodiment-4")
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
