"""Lithography lens with a concave mirror, 193 nm, NA 1.1, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 40.576559  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, -1.188191e-08, 1.967391e-13, -7.746732e-18, 4.382264e-23, 4.532193e-26, -3.233502e-30),
    8: (0.0, 3.591288e-09, -3.350971e-14, 1.502596e-18, 2.954168e-23, -6.493001e-28, 3.320789e-32),
    10: (0.0, -4.79118e-09, 6.912483e-14, 2.275816e-19, 1.312434e-22, -4.7489e-27, 1.399914e-31),
    12: (0.0, -8.429951e-10, -5.232984e-15, -3.132061e-19, -2.344674e-23, 6.334947e-28, -1.231728e-32),
    15: (0.0, -8.429951e-10, -5.232984e-15, -3.132061e-19, -2.344674e-23, 6.334947e-28, -1.231728e-32),
    17: (0.0, -4.79118e-09, 6.912483e-14, 2.275816e-19, 1.312434e-22, -4.7489e-27, 1.399914e-31),
    19: (0.0, 3.591288e-09, -3.350971e-14, 1.502596e-18, 2.954168e-23, -6.493001e-28, 3.320789e-32),
    27: (0.0, 5.683539e-09, -6.541643e-15, 2.750649e-19, -5.788139e-23, 2.220373e-27, -8.916186e-32),
    33: (0.0, 8.560622e-09, 1.349963e-12, -1.587936e-16, 8.00824e-21, -2.874374e-25, 6.21892e-30),
    35: (0.0, 2.328354e-08, -2.144034e-12, 1.398657e-16, -5.252748e-21, 1.188241e-25, -1.696094e-30),
    37: (0.0, -1.335791e-09, 8.056724e-13, -4.148247e-17, 9.137514e-22, -1.616592e-26, 2.274089e-31),
    47: (0.0, 1.418195e-08, -1.409773e-12, 6.196993e-17, -1.830118e-21, 3.946542e-26, -2.728014e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 10.0, 1.56018811),
    (INF, 1.0, None),
    (319.475286, 20.000234, 1.56018811),
    (995.269474, 68.424969, None),  # 5
    (INF, 169.872505, None),
    (-970.753457, 44.999585, 1.56018811),
    (-327.540786, 217.911147, None),
    (-231.387741, 17.5, 1.56018811),
    (-1065.06289, 48.294619, None),  # 10
    (-196.821494, 17.5, 1.56018811),
    (-525.772724, 32.979078, None),
    (INF, 0.0, None),
    (-264.796887, -32.979078, "mirror"),
    (-525.772724, -17.5, 1.56018811),  # 15
    (-196.821494, -48.294619, None),
    (-1065.06289, -17.5, 1.56018811),
    (-231.387741, -217.911147, None),
    (-327.540786, -44.999585, 1.56018811),
    (-970.753457, -181.477269, None),  # 20
    (INF, -128.395393, None),
    (INF, -24.998738, None),
    (-312.774233, -50.00013, 1.56018811),
    (938.03968, -2.332118, None),
    (-715.324368, -28.435222, 1.56018811),  # 25
    (1554.047709, -0.949762, None),
    (-626.921957, -28.002516, 1.56018811),
    (1428.035483, -37.991193, None),
    (309.1562, -9.521188, 1.56018811),
    (562.362375, -181.567266, None),  # 30
    (173.995248, -9.499422, 1.56018811),
    (-247.888809, -29.437283, None),
    (-8340.117725, -32.129675, 1.56018811),
    (312.940978, -7.46454, None),
    (-929.377252, -44.625129, 1.56018811),  # 35
    (333.512913, -0.949477, None),
    (-591.097249, -44.418308, 1.56018811),
    (1614.017804, -24.278142, None),
    (INF, 23.329538, None),
    (-302.573027, -9.498538, 1.56018811),  # 40
    (-225.452829, -23.324104, None),
    (-374.450165, -43.305784, 1.56018811),
    (1347.892608, -0.947859, None),
    (-302.595256, -44.140336, 1.56018811),
    (12394.382724, -0.947473, None),  # 45
    (-220.761542, -40.029388, 1.56018811),
    (-809.070272, -0.946947, None),
    (-163.063737, -40.300977, 1.56018811),
    (-762.111474, -0.946425, None),
    (-139.902742, -77.435206, 1.56018811),  # 50
    (INF, -2.0, 1.43667693),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995930B2/table-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
