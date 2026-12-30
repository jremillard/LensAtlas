"""Wide-angle lens, 4 elements, 2.12 mm, f/1.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.7555, 0.034041, -0.0080765, 0.0014062, -0.00015606, 1.0588e-05, -3.9081e-07, 5.9438e-09),
    2: (-95.1368, 0.073896, -0.02888, 0.006803, -0.00086467, 3.3052e-05, 3.3156e-06, -2.6446e-07),
    3: (-1.6427, -0.065245, 0.071411, -0.063672, 0.029487, -0.0075443, 0.0010446, -6.3054e-05),
    4: (-3.1739, 0.023701, 0.02633, 0.024014, -0.11509, 0.14037, -0.074699, 0.016435),
    6: (-10.6272, -0.0018155, -0.002291, 0.00092594, -0.00024352, -3.1695e-05, 3.6825e-05, -4.7794e-06),
    7: (-0.5329, -0.010641, -0.004972, 0.015785, -0.011506, 0.0040812, -0.00073324, 5.3484e-05),
    8: (-5.9114, 0.020738, -0.013888, 0.0087375, -0.0031144, 0.00055258, -4.8435e-05, 1.6643e-06),
    9: (-10.062, 0.032409, -0.034198, 0.021306, -0.0073169, 0.0013322, -0.00012372, 4.6292e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.682, 0.8516, 1.53),  # 1
    (-107.1318, 0.079, None),
    (1.3721, 0.7687, 1.62),
    (1.8804, 0.5977, None),
    (INF, 0.6209, None),  # 5
    (6.3976, 1.9829, 1.53),
    (-1.8668, 0.03, None),
    (2.4322, 0.8604, 1.53),
    (3.3485, 1.5084, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3197, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866391B2/table-7")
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
