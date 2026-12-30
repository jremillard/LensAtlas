"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 8.8692e-07, 2.2057e-10, -1.0552e-13, 3.1757e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (164.1239, 8.9717, 1.60311),  # 1
    (73.3433, 41.1573, None),
    (932.0756, 13.805, 1.58267),
    (-295.9703, 6.9013, None),
    (213.313, 12.8309, 1.80518),  # 5
    (237.4965, 3.6139, 1.49831),
    (86.9413, 29.8399, None),
    (95.4424, 34.509, 1.6425),
    (-142.9065, 1.7284, None),
    (INF, 5.4955, None),  # 10
    (413.2088, 2.9224, 1.58904),
    (88.1594, 23.2212, None),
    (-53.4586, 6.6922, 1.504),
    (-98.7747, 5.5373, None),
    (-82.0987, 4.0442, 1.84666),  # 15
    (340.9848, 25.2433, 1.7725),
    (-78.4058, 0.3451, None),
    (1532.1063, 18.9786, 1.7725),
    (-111.1287, 130.761019, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
