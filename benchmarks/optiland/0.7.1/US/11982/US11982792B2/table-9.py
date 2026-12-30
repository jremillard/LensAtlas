"""Wide-angle lens, 6 elements, 2.72 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.10171, -0.30669, 7.3998, -81.665, 559.34, -2392.7, 6226.6, -9006.3, 5544.2),
    2: (-99.0, -0.33583, 1.0659, -1.6895, -6.6699, 97.743, -476.73, 1252.4, -1762.2, 1053.3),
    3: (-9.6257, -0.41439, 1.3265, -9.6256, 74.644, -407.12, 1433.1, -3092.0, 3705.9, -1880.5),
    4: (0.0, -0.093142, -1.0268, 8.086, -39.023, 118.43, -225.27, 247.21, -117.49, -22.883),
    5: (0.3341, -0.14208, -0.41944, 2.9217, -10.188, 23.165, -34.592, 32.472, -17.308, 3.9895),
    6: (0.0, -0.16157, 0.059533, -0.0027317, 0.077584, -0.2803, 0.30431, -0.089284, -0.045301, 0.023216),
    7: (1.6763, -0.46051, 1.6373, -8.5133, 34.035, -95.3, 186.47, -255.26, 242.33, -155.05),
    8: (0.0, -0.45853, 0.46053, 4.1687, -39.332, 176.37, -510.16, 1031.8, -1505.4, 1597.8),
    9: (0.0, -0.034195, -0.6973, 5.8893, -26.903, 85.171, -207.37, 394.18, -568.84, 603.14),
    10: (-1.0023, 1.3441, -5.8411, 23.513, -76.07, 187.28, -346.64, 480.93, -498.52, 382.95),
    11: (-1.0, -0.36325, 0.66386, -1.094, 0.96562, -0.22008, -0.45432, 0.59971, -0.38914, 0.16117),
    12: (-4.2335, -0.13661, 0.28248, -0.54784, 0.6681, -0.53844, 0.30161, -0.12093, 0.035202, -0.0074534),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-114.3881, 0.2518, 1.62),  # 1
    (-30.4468, 0.035, None),
    (6.802, 0.5295, 1.55),
    (-1.6123, 0.035, None),
    (4.1615, 0.232, 1.67),  # 5
    (1.6917, 0.2832, None),
    (4.0369, 0.2554, 1.62),
    (2.502, 0.2478, None),
    (-3.615, 0.795, 1.55),
    (-0.5973, 0.035, None),  # 10
    (2.0449, 0.3683, 1.54),
    (0.4986, 0.5813, None),
    (INF, 0.21, 1.52),
    (INF, 0.5307, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11982792B2/table-9")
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
