"""Wide-angle lens, 6 elements, 4.05 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.091283, -0.028483, 0.33861, -1.6171, 4.8446, -8.8524, 9.6834, -5.82, 1.4763),
    2: (0.0, -0.1359, 0.076621, 0.031502, -0.22829, 0.87843, -1.8649, 2.2049, -1.3517, 0.3357),
    3: (13.9584, -0.067073, 0.041646, -0.015245, 0.099519, -0.30175, 0.39381, -0.26508, 0.092093, -0.012974),
    4: (0.0, -0.0070343, -0.10883, 0.15881, -0.17744, 0.17966, -0.17691, 0.13197, -0.056713, 0.010268),
    5: (-2.6966, -0.13215, 0.060374, -0.23825, 0.54643, -0.71595, 0.57762, -0.27829, 0.073158, -0.0081001),
    6: (0.0, -0.16838, 0.16368, -0.34608, 0.55024, -0.57698, 0.39002, -0.16293, 0.037555, -0.0032505),
    7: (-82.0049, -0.14538, 0.090383, -0.060731, 0.070774, -0.10543, 0.11005, -0.068879, 0.023218, -0.0031926),
    8: (0.0, -0.15932, 0.18187, -0.60637, 1.9134, -4.3251, 6.9198, -7.9757, 6.6918, -4.0882),
    9: (0.0, -0.034929, 0.18013, -0.63344, 1.3799, -2.0178, 2.0743, -1.5382, 0.83261, -0.32928),
    10: (-0.9703, 0.32272, -0.38751, 0.32863, -0.12442, -0.064595, 0.12293, -0.084955, 0.03549, -0.0098997),
    11: (0.0, 0.25421, -0.56543, 0.72359, -0.63561, 0.39814, -0.18135, 0.060737, -0.015017, 0.0027308),
    12: (-1.0, -0.24554, 0.13852, -0.064294, 0.021956, -0.0052526, 0.00082851, -7.1574e-05, -6.481e-07, 1.074e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-982456.8642, 0.278, 1.62),  # 1
    (-23.4671, 0.0904, None),
    (8.1316, 0.7528, 1.55),
    (-2.6035, 0.03, None),
    (3.2317, 0.215, 1.67),  # 5
    (1.8866, 0.4986, None),
    (38.0262, 0.3427, 1.62),
    (6.214, 0.4524, None),
    (-11.7571, 1.0181, 1.55),
    (-0.9701, 0.2607, None),  # 10
    (-11.7154, 0.5971, 1.54),
    (1.1378, 0.7076, None),
    (INF, 0.21, 1.52),
    (INF, 0.6394, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12566317B2/table-11")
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
