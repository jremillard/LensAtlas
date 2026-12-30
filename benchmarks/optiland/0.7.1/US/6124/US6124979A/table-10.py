"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.41, table 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.545  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.473834, 8.8550696e-06, -5.7664913e-09, 2.9296661e-12, -7.8309191e-16),
    2: (4.2982702, 8.1290164e-06, -5.3926748e-09, 9.480099e-13, -3.0769234e-16),
    18: (-477.9082, -2.0262712e-05, 1.0108995e-08, 9.7495111e-12, -8.7215662e-15),
    19: (0.64989954, 5.5940936e-06, 1.5675433e-08, -1.7502264e-11, 1.4562672e-14),
    20: (2.4816351, 4.3202701e-05, -5.4082587e-08, 3.5894315e-11, -1.2801643e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (77.045, 13.427, None),
    (67.366, 3.0, 1.51877),
    (25.86, 9.0, None),
    (38.558, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-82.0, 2.7, 1.51877),
    (500.0, 0.80331, None),
    (42.628, 5.7, 1.8553),
    (-1000.0, 0.8744, None),  # 10
    (2334.3, 4.9, 1.83945),
    (-49.0, 9.0752, None),
    (-27.05, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-38.38, 5.7685, None),  # 15
    (48.639, 17.5, 1.62293),
    (-103.32, 9.8488, None),
    (502.17, 8.7, 1.49345),
    (-39.0, 9.7504, None),
    (-58.498, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 3.24, 1.44712),
    (INF, 0.9, 1.51877),
    (INF, 5.5, 1.44712),
    (INF, 4.1, 1.46624),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124979A/table-10")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
