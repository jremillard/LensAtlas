"""Wide projection lens with room for a folding mirror, 10.44 mm F/2, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 9
EPD = 0.52  # no value depends on it
DISTANCE = 652.936  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.1118e-06, 7.0652e-10, -3.8482e-13, -1.364e-16, 6.7221e-20, 1.2999e-23),
    2: (-0.6, -2.1782e-06, -2.2941e-09, 7.549e-12, 7.2025e-15, -1.4488e-17, -2.032e-20),
    3: (-112.6, -8.0401e-06, 3.8691e-09, 3.2911e-12, -6.4601e-15, -1.6056e-17, 1.6963e-20),
    4: (-0.4, -3.7959e-06, 6.5386e-09, -2.1568e-11, 3.2886e-14, 6.253e-18, -6.8868e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (165.1257, 5.0, 1.49378),  # 1
    (20.9729, 25.17902, None),
    (-487.0656, 7.0, 1.49378),
    (24.7445, 36.49893, None),
    (312.8584, 17.0, 1.72793),  # 5
    (-31.9325, 3.0, 1.73429),
    (-58.8083, 25.92929, None),
    (INF, 24.0, None),
    (INF, 8.5, None),
    (INF, 15.55149, None),  # 10
    (-180.0, 4.0, 1.49845),
    (-68.8387, 0.82098, None),
    (-160.0, 8.8, 1.49845),
    (-21.5804, 1.4, 1.83945),
    (-56.2356, 0.3, None),  # 15
    (45.2733, 9.0, 1.62286),
    (-91.0958, 0.3, None),
    (56.0, 1.7, 1.83945),
    (20.3047, 13.5, 1.49845),
    (-69.6734, 3.5, None),  # 20
    (INF, 1.5, 1.51825),
    (INF, 1.0, None),
    (INF, 25.0, 1.59143),
    (INF, 1.0, None),
    (INF, 1.5, 1.51825),  # 25
    (INF, 2.55, None),
    (INF, 0.7, 1.51825),
    (INF, 0.48081, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7145729B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[5:7], front=1.72793, first=6))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_6"] = 1 / focal_length(build(ROWS[12:14], first=13))
out["element_7"] = 1 / focal_length(build(ROWS[13:15], front=1.49845, first=14))
out["element_8"] = 1 / focal_length(build(ROWS[15:17], first=16))
out["element_9"] = 1 / focal_length(build(ROWS[17:19], first=18))
out["element_10"] = 1 / focal_length(build(ROWS[18:20], front=1.83945, first=19))
print(json.dumps(out))
