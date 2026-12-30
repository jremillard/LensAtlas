"""Camera lens, 7 elements, 2.245 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-8.6873, -0.0034428, 5.1418e-06, -0.00077574, 0.00021516, -3.1262e-05),
    11: (5.4719, -0.0080609, 3.2449e-05, -0.00029764, 5.7982e-05, -5.3481e-06),
    14: (-7.6567, 0.0061786, -0.00088641, 0.00010347, -7.7893e-06, 2.2764e-07),
    15: (-7.0835, -0.0024097, 0.00053792, -1.4962e-05, -2.6757e-06, 1.0881e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.706, 1.0, 1.9537),  # 1
    (4.85, 2.727, None),
    (415.404, 0.5, 1.5688),
    (2.456, 2.832, None),
    (7.536, 1.218, 1.9537),  # 5
    (275.631, 0.5, None),
    (INF, 0.7, None),
    (-15.181, 1.272, 1.883),
    (-4.955, 0.3, None),
    (7.85, 1.821, 1.5533),  # 10
    (-8.471, 0.413, None),
    (-7.415, 0.3, 2.0027),
    (7.008, 0.3, None),
    (4.093, 2.749, 1.5533),
    (-5.025, 1.668, None),  # 15
    (INF, 0.7, 1.5168),
    (INF, 1.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11022789B2/table-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
