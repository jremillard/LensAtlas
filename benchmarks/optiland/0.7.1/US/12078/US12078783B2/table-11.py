"""Wide-angle lens, 5 elements, 1.62 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    1: (-94.6706, 0.31959, 0.25277, -4.0965, 20.111, -61.549, 128.74, -188.14, 191.85, -133.69, 60.632, -16.112, 1.9003),
    2: (99.0, 0.55108, 0.32978, -14.03, 130.11, -750.03, 2963.7, -8155.2, 15517.0, -19911.0, 16363.0, -7746.0, 1602.5),
    4: (99.0, -0.23024, -10.285, 692.92, -27061.0, 596790.0, -6457000.0, -7846400.0, 1225700000.0, -17026000000.0, 117260000000.0, -421010000000.0, 628940000000.0),
    5: (3.6552, -0.56657, -8.5671, 140.9, -1528.7, 11191.0, -48409.0, 71103.0, 407370.0, -2681400.0, 7056300.0, -9294300.0, 5032100.0),
    6: (-99.0, 0.04507, -7.3074, 60.947, -560.11, 4678.8, -27487.0, 109530.0, -297480.0, 544960.0, -645820.0, 447430.0, -137550.0),
    7: (-9.0194, 0.077938, 1.1501, -31.775, 216.75, -823.88, 2062.1, -3614.3, 4518.0, -3980.3, 2358.1, -843.59, 137.53),
    8: (-99.0, 0.21255, 1.2493, -11.449, 38.545, -87.692, 211.84, -529.06, 982.97, -1177.6, 858.64, -347.52, 59.945),
    9: (-2.1502, 0.49274, -3.9456, 15.169, -41.017, 99.202, -230.76, 438.88, -586.19, 512.42, -277.71, 84.562, -11.055),
    10: (-0.7787, 0.19252, -3.7168, 14.226, -33.641, 52.777, -56.334, 41.572, -21.281, 7.4441, -1.7032, 0.23041, -0.014008),
    11: (-0.8945, -1.1669, 1.5856, -1.931, 1.6749, -0.95748, 0.32531, -0.037949, -0.019212, 0.01083, -0.0025295, 0.00030262, -1.5148e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.5812, 0.3814, 1.55),  # 1
    (12.4531, 0.4635, None),
    (INF, 0.0368, None),
    (-500.0, 0.5751, 1.55),
    (-2.0179, 0.0826, None),  # 5
    (2.8045, 0.23, 1.68),
    (2.4744, 0.1207, None),
    (-6.7246, 0.7974, 1.55),
    (-0.6859, 0.03, None),
    (1.6524, 0.4408, 1.67),  # 10
    (0.6571, 0.6639, None),
    (INF, 0.21, 1.52),
    (INF, 0.1741, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12078783B2/table-11")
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
