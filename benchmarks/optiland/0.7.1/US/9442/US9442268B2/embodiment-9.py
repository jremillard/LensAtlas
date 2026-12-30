"""Miniature camera lens, 3 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.41142, -0.40899, 5.4582, -97.52, 656.17, -1838.4, 0.0, 0.0),
    3: (52.284, -0.81136, -1.8293, 7.4055, -176.0, 270.93, 0.0, 0.0),
    4: (0.62356, -0.51432, -2.7257, 105.4, -408.29, -27.289, 0.0, 0.0),
    5: (2.638, -0.67133, 9.5694, -8.8113, 119.17, -343.71, 405.88, 0.0),
    6: (-2.7816, -2.1942, 4.7232, -7.0657, 6.638, -2.555, 0.0, 0.0),
    7: (-4.0543, -1.1362, 1.9954, -2.6424, 1.5444, 0.56994, -1.4095, 0.61092),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.08, None),  # 1
    (0.727, 0.36, 1.544),
    (5.739, 0.192, None),
    (-0.716, 0.23, 1.64),
    (-1.002, 0.31, None),  # 5
    (0.833, 0.315, 1.544),
    (0.682, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.322, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9442268B2/embodiment-9")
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
print(json.dumps(out))
