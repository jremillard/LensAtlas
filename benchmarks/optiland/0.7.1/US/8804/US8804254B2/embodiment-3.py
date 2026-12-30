"""Miniature camera lens, 5 elements, 6.027 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0033623, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-6.4484, 0.0098646, -0.0083812, 0.0033896, -0.00078633, 8.0759e-05, 0.0),
    3: (-9.7224, 0.01081, -0.0061603, 0.0011717, -2.4139e-06, 0.0, 0.0),
    4: (-1.5699, -0.0277, 0.0123, -0.0047933, 0.00115, -0.00013477, 0.0),
    5: (0.0, -0.0065079, 0.0027239, 7.0239e-05, 4.1618e-05, -2.0729e-05, 0.0),
    6: (0.0, -0.00052752, -0.00068032, -0.00034845, 0.00020978, -8.5076e-06, 0.0),
    7: (0.1681, 0.0326, -0.0014164, -0.00017311, 4.5567e-05, -3.1961e-06, 0.0),
    8: (-2.3537, 0.00014097, 0.0014685, 6.2108e-05, -4.0905e-05, 1.584e-06, 1.7365e-07),
    9: (-5.2912, -0.0183, 0.0013137, -2.8475e-05, 0.0, 0.0, 0.0),
    10: (-5.7931, -0.0094451, 0.00068351, -4.6468e-05, 1.3559e-06, -1.19427e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-400.0, 2.187, 1.5346),  # 1
    (-3.4091, 0.3728, None),
    (5.366, 0.6639, 1.634),
    (2.2956, 0.3238, None),
    (6.6288, 0.6825, 1.5346),  # 5
    (-16.3429, 1.6121, None),
    (-2.7222, 0.6456, 1.5346),
    (-1.5772, 0.0569, None),
    (5.6191, 1.4146, 1.5346),
    (1.7763, 0.62, None),  # 10
    (INF, 0.3, 1.5167),
    (INF, 1.1515, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8804254B2/embodiment-3")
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
