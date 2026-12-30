"""Wide projection lens with room for a folding mirror, 10.08 mm F/2.39, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 8
EPD = 0.5  # no value depends on it
DISTANCE = 757.659  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6329e-07, 8.8081e-10, -5.7917e-13, -9.2387e-17, 1.4153e-19, -2.7383e-23),
    2: (-0.6, 1.7372e-06, -1.4922e-09, 6.9657e-12, 4.7138e-15, -1.014e-17, -1.2935e-20),
    3: (-112.6, -4.9706e-06, -2.3089e-09, 4.129e-12, 6.3611e-15, -8.5788e-18, 4.9547e-22),
    4: (-0.4, -9.5107e-06, -1.1104e-08, -2.1062e-12, 2.8865e-14, 3.7704e-17, -1.079e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.2403, 4.67, 1.49378),  # 1
    (21.0583, 27.64496, None),
    (-683.1154, 4.0, 1.49378),
    (22.0582, 43.41221, None),
    (283.8626, 8.0, 1.76076),  # 5
    (-69.0131, 33.34872, None),
    (INF, 24.363, None),
    (INF, 6.0, None),
    (INF, 15.43399, None),
    (-225.2536, 8.6, 1.49845),  # 10
    (-17.746, 1.4, 1.79196),
    (-42.0341, 3.67465, None),
    (47.7023, 8.5, 1.49845),
    (-50.3413, 0.3, None),
    (51.0, 1.7, 1.79196),  # 15
    (19.1644, 12.0, 1.49845),
    (-79.236, 3.73, None),
    (INF, 25.0, 1.51825),
    (INF, 0.22, None),
    (INF, 3.0, 1.46618),  # 20
    (INF, 5.77146, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7145729B2/example-5")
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
out["element_4"] = 1 / focal_length(build(ROWS[9:11], first=10))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], front=1.49845, first=11))
out["element_6"] = 1 / focal_length(build(ROWS[12:14], first=13))
out["element_7"] = 1 / focal_length(build(ROWS[14:16], first=15))
out["element_8"] = 1 / focal_length(build(ROWS[15:17], front=1.79196, first=16))
print(json.dumps(out))
